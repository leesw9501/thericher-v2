import json
from dataclasses import replace
from datetime import timedelta
from hashlib import sha256

import numpy as np
import pytest

from test_kis_paper_h3_producer import (  # noqa: F401
    JAN_CLOSE,
    JAN_KEYS,
    JAN_LIMIT,
    JAN_OPEN,
    SOURCE,
    dated_run,
    validate_jan_input,
)
from thericher_v2.ops import h3_jan4_data_owner as owner
from thericher_v2.ops import h3_jan5_fixed_half_forecast as forecast


@pytest.fixture
def host(dated_run):  # noqa: F811
    options, calls, set_clock = dated_run
    evidence = owner.Jan4DataEvidence(owner.RUN, SOURCE, "6" * 64, "7" * 64, "5" * 64)
    pins = owner.Jan4DataPins(
        options["market_root"], options["artifact_root"], options["input_root"], evidence, True
    )

    def parse_input(root, **binding):
        header = json.loads((root / "INPUT.json").read_bytes())
        with np.load(root / "INPUT.npz", allow_pickle=False) as archive:
            arrays = dict(archive)
        validate_jan_input(arrays, header, **binding)
        set_clock(JAN_CLOSE)
        return arrays, header

    def probe(expected):
        assert expected == pins
        return evidence

    kwargs = {
        key: options[key]
        for key in ("clock", "config_loader", "prefix_features", "monotonic", "sleeper")
    }
    return pins, dict(kwargs, probe=probe, parse_input=parse_input), calls, set_clock


pytestmark = pytest.mark.parametrize("dated_run", [JAN_OPEN], indirect=True)


def test_native_jan4_owner_result_joins_forecast_input(host, tmp_path):
    pins, kwargs, calls, _ = host
    result = owner.run_jan4_data_owner(pins, **kwargs)
    assert calls == ["POST"] + ["GET"] * 19
    assert result.pins == pins
    ready = (pins.input_root / "READY.json").read_bytes()
    assert sha256(ready).hexdigest() == result.ready_sha256
    assert json.loads(ready)["ready_at"] == JAN_CLOSE.isoformat()
    for field in (
        "data_source_sha256",
        "session_basis_sha256",
        "data_owner_sha256",
        "parser_sha256",
    ):
        other = replace(pins, evidence=replace(pins.evidence, **{field: "9" * 64}))
        assert replace(result, pins=other).result_sha256 != result.result_sha256
    assert replace(result, ready_sha256="9" * 64).result_sha256 != result.result_sha256
    assert not list(tmp_path.rglob("OWNER-CLOSED.json"))

    evidence = result.pins.evidence
    close = forecast.Jan4InputClose(
        evidence.data_source_sha256,
        result.result_sha256,
        "8" * 64,
        JAN_CLOSE + timedelta(seconds=5),
        0,
    )
    bind = dict(
        forecast_source_sha256="1" * 64,
        owner_closed=lambda observed: observed == close,
    )
    with pytest.raises(ValueError, match="jan5_jan4_owner_close"):
        forecast.bind_closed_jan4_input(result, replace(close, exit_code=1), **bind)
    with pytest.raises(ValueError, match="jan5_jan4_owner_close"):
        forecast.bind_closed_jan4_input(result, replace(close, result_sha256="f" * 64), **bind)
    fore = forecast.bind_closed_jan4_input(result, close, **bind)
    assert fore.data_owner_sha256 == close.closure_sha256
    assert fore.parser_sha256 == evidence.parser_sha256
    arrays, header = forecast.read_jan4_input_for_forecast(
        pins.input_root,
        pins.artifact_root / "capture-state.json",
        fore,
        clock=lambda: forecast.OPENS,
        validate_input=validate_jan_input,
    )
    assert arrays["key"].tolist() == JAN_KEYS
    assert header["role"] == forecast.ROLE


@pytest.mark.parametrize(
    "changes",
    [
        None,
        {"source_run": "h3-nov27-modp1-owner-20261127-v1"},
        {"data_source_sha256": "9" * 64},
        {"session_basis_sha256": "9" * 64},
        {"data_owner_sha256": "9" * 64},
    ],
)
def test_withholds_before_config_storage_or_wire_on_crossed_evidence(host, tmp_path, changes):
    pins, kwargs, calls, _ = host
    observed = None if changes is None else replace(pins.evidence, **changes)
    kwargs.update(probe=lambda _: observed, config_loader=pytest.fail)
    with pytest.raises(ValueError, match="jan4_data_evidence"):
        owner.run_jan4_data_owner(pins, **kwargs)
    assert not calls and not list(tmp_path.iterdir())


@pytest.mark.parametrize("stamp", [JAN_OPEN - timedelta(seconds=1), JAN_CLOSE, JAN_LIMIT])
def test_denies_missed_window_before_even_probing(host, stamp):
    pins, kwargs, calls, set_clock = host
    set_clock(stamp)
    kwargs["probe"] = lambda _: pytest.fail("probed outside the start window")
    with pytest.raises(ValueError, match="jan4_data_clock"):
        owner.run_jan4_data_owner(pins, **kwargs)
    assert not calls


def test_rechecks_exact_owner_at_native_effects(host):
    pins, kwargs, calls, _ = host
    kwargs["probe"] = lambda _: pins.evidence if not calls else None
    with pytest.raises(ValueError, match="jan4_data_evidence"):
        owner.run_jan4_data_owner(pins, **kwargs)
    assert calls == ["POST"]
    assert not pins.input_root.exists()


def test_existing_run_is_not_adopted_or_retried(host):
    pins, kwargs, calls, _ = host
    pins.input_root.mkdir()
    ready = pins.input_root / "READY.json"
    ready.write_bytes(b"invented prior READY")
    kwargs["config_loader"] = pytest.fail
    with pytest.raises(ValueError, match="fresh_roots_required"):
        owner.run_jan4_data_owner(pins, **kwargs)
    assert ready.read_bytes() == b"invented prior READY"
    assert not calls and not pins.market_root.exists()


def test_real_parser_substitution_refused_before_storage_or_wire(host, tmp_path):
    pins, kwargs, calls, _ = host
    pins = replace(pins, synthetic=False)
    with pytest.raises(ValueError, match="jan4_h123_parser_pin"):
        owner.run_jan4_data_owner(
            pins,
            **(
                kwargs
                | {
                    "probe": lambda _: pins.evidence,
                    "parse_input": None,
                    "parser_source": b"untrusted replacement",
                }
            ),
        )
    fore = forecast.Jan5ForecastPins(*(digit * 64 for digit in "123456"))
    with pytest.raises(ValueError, match="jan5_parser_source_required"):
        forecast.read_jan4_input_for_forecast(
            pins.input_root,
            pins.artifact_root / "capture-state.json",
            fore,
            clock=lambda: forecast.OPENS,
            validate_input=pytest.fail,
        )
    with pytest.raises(ValueError, match="jan4_h123_parser_pin"):
        forecast.read_jan4_input_for_forecast(
            pins.input_root,
            pins.artifact_root / "capture-state.json",
            fore,
            clock=lambda: forecast.OPENS,
            parser_source=b"untrusted replacement",
        )
    assert not calls and not list(tmp_path.iterdir())


@pytest.mark.parametrize("failure", ["basis_during_parse", "cutoff_during_parse", "changed_ready"])
def test_withholds_result_on_late_drift(host, failure):
    pins, kwargs, calls, set_clock = host
    parse = kwargs["parse_input"]
    ready = pins.input_root / "READY.json"
    changed = False

    def parse_after_capture(root, **binding):
        nonlocal changed
        parsed = parse(root, **binding)
        if failure == "cutoff_during_parse":
            set_clock(JAN_LIMIT)
        changed = failure == "basis_during_parse"
        return parsed

    def probe(_):
        if failure == "changed_ready" and ready.exists():
            ready.write_bytes(b"changed")
        if changed:
            return replace(pins.evidence, session_basis_sha256="9" * 64)
        return pins.evidence

    kwargs.update(parse_input=parse_after_capture, probe=probe)
    with pytest.raises(ValueError, match="jan4_data_(evidence|clock|ready_changed)"):
        owner.run_jan4_data_owner(pins, **kwargs)
    assert calls == ["POST"] + ["GET"] * 19
    assert ready.exists() is (failure == "changed_ready")
