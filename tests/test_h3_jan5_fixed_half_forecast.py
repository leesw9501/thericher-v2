import json
import os
from dataclasses import replace
from datetime import timedelta
from hashlib import sha256

import numpy as np
import pytest

from test_h3_jan8_h3_target import invented  # noqa: F401
from test_kis_paper_h3_producer import (  # noqa: F401
    JAN_CLOSE,
    JAN_OPEN,
    dated_run,
    validate_jan_input,
)
from test_nov30_h3_checkpoint_loader import SCALE, arrays, synthetic  # noqa: F401
from thericher_v2.data.kis_paper_h3_producer import produce_jan4_h3_publisher_input_once
from thericher_v2.ops import h3_jan5_fixed_half_forecast as forecast


@pytest.fixture
def cohort(arrays):  # noqa: F811
    return dict(
        arrays,
        key=np.array(forecast.KEYS),
        context_close=np.full(17, forecast.CONTEXT_CLOSE.isoformat()),
        decision_at=np.full(17, forecast.DECISION.isoformat()),
    )


HEADER = {"role": forecast.ROLE, "role_start": 0, "role_stop": 1}


def test_jan5_runs_both_pinned_cpu_heads_in_order(cohort, synthetic):  # noqa: F811
    calls = []

    def admit(name):
        calls.append(name)
        return True

    result = forecast.score_jan5_fixed_half(
        cohort, HEADER, read_model_members=lambda: synthetic, before_forward=admit
    )
    assert calls == ["SELF", "OLD60"]
    assert result["SELF"] == pytest.approx([2 * i * SCALE for i in range(17)])
    assert result["OLD60"] == pytest.approx([-2 * i * SCALE for i in range(17)])
    assert result["BLEND"] == pytest.approx([0] * 17)


@pytest.mark.parametrize("field", ["key", "context_close", "decision_at", "target"])
def test_crossed_or_target_input_refused_before_model_read(cohort, field):
    cohort[field] = np.full(17, "wrong")

    def no_models():
        pytest.fail("read model members for wrong cohort")

    with pytest.raises(ValueError, match="jan5_fixed_half_.*_invalid"):
        forecast.score_jan5_fixed_half(
            cohort, HEADER, read_model_members=no_models, before_forward=lambda _: True
        )


def test_no_partial_blend_when_second_head_is_not_admitted(cohort, synthetic):  # noqa: F811
    with pytest.raises(ValueError, match="owner_invalid"):
        forecast.score_jan5_fixed_half(
            cohort,
            HEADER,
            read_model_members=lambda: synthetic,
            before_forward=lambda name: name == "SELF",
        )


def test_preopen_attempt_binds_one_seal_and_independent_owner_close(
    cohort,
    synthetic,  # noqa: F811
    tmp_path,
):
    pins = forecast.Jan5ForecastPins(*(digit * 64 for digit in "123456"))
    root = tmp_path / "cohort"
    callbacks = dict(
        clock=lambda: forecast.OPENS,
        owner_ready=lambda: True,
        data_closure=lambda evidence: evidence == pins,
        read_input=lambda evidence: (cohort, HEADER) if evidence == pins else pytest.fail(),
        read_model_members=lambda: synthetic,
    )
    seal_sha = forecast.seal_jan5_fixed_half_forecast(root, pins, **callbacks)
    with pytest.raises(FileExistsError):
        forecast.seal_jan5_fixed_half_forecast(root, pins, **callbacks)

    seal = (root / "SEAL.json").read_bytes()
    assert sha256(seal).hexdigest() == seal_sha
    assert json.loads(seal)["trade_authority"] is False
    close = forecast.Jan5ForecastClose(
        pins.forecast_source_sha256, seal_sha, forecast.OPENS + timedelta(seconds=1), 0
    )
    read = forecast.read_jan5_fixed_half_seal
    after = dict(clock=lambda: forecast.RELEASE, owner_closed=lambda value: value == close)
    early = after | {"clock": lambda: forecast.RELEASE - timedelta(seconds=1)}
    with pytest.raises(ValueError, match="close"):
        read(root, pins, close, **early)
    with pytest.raises(ValueError, match="close"):
        read(root, pins, replace(close, exit_code=1), **after)
    with pytest.raises(ValueError, match="seal_binding"):
        read(root, replace(pins, data_ready_sha256="0" * 64), close, **after)
    assert read(root, pins, close, **after) == pytest.approx([0] * 17)
    (root / "SEAL.json").write_bytes(seal + b" ")
    with pytest.raises(ValueError, match="seal_digest"):
        read(root, pins, close, **after)


def test_missed_start_and_unknown_input_closure_never_open_input(tmp_path):
    pins = forecast.Jan5ForecastPins(*(digit * 64 for digit in "123456"))
    root = tmp_path / "cohort"
    with pytest.raises(ValueError, match="clock"):
        forecast.seal_jan5_fixed_half_forecast(
            root,
            pins,
            clock=lambda: forecast.LAST_START,
            owner_ready=lambda: True,
            data_closure=lambda _: True,
            read_input=lambda _: pytest.fail(),
            read_model_members=pytest.fail,
        )
    with pytest.raises(ValueError, match="evidence"):
        forecast.seal_jan5_fixed_half_forecast(
            root,
            pins,
            clock=lambda: forecast.OPENS,
            owner_ready=lambda: True,
            data_closure=lambda _: False,
            read_input=lambda _: pytest.fail(),
            read_model_members=pytest.fail,
        )
    assert not root.exists()


@pytest.mark.parametrize("dated_run", [JAN_OPEN], indirect=True)
def test_invented_native_jan4_ready_to_preopen_seal(
    dated_run,  # noqa: F811
    synthetic,  # noqa: F811
    tmp_path,
):
    options, calls, set_clock = dated_run

    def parse_input(root, **pins):
        header = json.loads((root / "INPUT.json").read_bytes())
        with np.load(root / "INPUT.npz", allow_pickle=False) as archive:
            parsed = dict(archive)
        validate_jan_input(parsed, header, **pins)
        set_clock(JAN_CLOSE)
        return parsed, header

    produced = produce_jan4_h3_publisher_input_once(**(options | {"parse_input": parse_input}))
    pins = forecast.Jan5ForecastPins(
        "1" * 64,
        produced.binding.source_sha256,
        "3" * 64,
        produced.ready_sha256,
        "5" * 64,
        "6" * 64,
        synthetic=True,
    )

    def read_input(evidence):
        return forecast.read_jan4_input_for_forecast(
            produced.input_root,
            produced.capture_state_path,
            evidence,
            clock=lambda: forecast.OPENS,
            validate_input=validate_jan_input,
        )

    seal_root = tmp_path / "jan5-forecast"
    seal_sha = forecast.seal_jan5_fixed_half_forecast(
        seal_root,
        pins,
        clock=lambda: forecast.OPENS,
        owner_ready=lambda: True,
        data_closure=lambda evidence: evidence == pins,
        read_input=read_input,
        read_model_members=lambda: synthetic,
    )
    raw = (seal_root / "SEAL.json").read_bytes()
    assert sha256(raw).hexdigest() == seal_sha
    assert json.loads(raw)["pins"]["synthetic"] is True
    assert calls == ["POST"] + ["GET"] * 19


def test_evaluation_joins_its_own_basis_and_released_native_marks(
    cohort,
    synthetic,  # noqa: F811
    invented,  # noqa: F811
    tmp_path,
):
    box, target, calls, write_target, _ = invented
    target_digest = write_target()
    assert calls == ["run", "market", "capture"]
    box.now = forecast.RELEASE
    root = tmp_path / "matched-forecast"
    pins = forecast.Jan5ForecastPins(
        *(d * 64 for d in "12345"), session_basis_sha256=target.session_basis_sha256
    )
    digest = forecast.seal_jan5_fixed_half_forecast(
        root,
        pins,
        clock=lambda: forecast.OPENS,
        owner_ready=lambda: True,
        data_closure=lambda evidence: evidence == pins,
        read_input=lambda _: (cohort, HEADER),
        read_model_members=lambda: synthetic,
    )
    close = forecast.Jan5ForecastClose(pins.forecast_source_sha256, digest, forecast.OPENS, 0)
    kwargs = dict(
        target_prebind_sha256=target.prebind_sha256,
        target_owner_sha256=target_digest,
        reader_ready=lambda: True,
        clock=lambda: box.now,
        forecast_owner_closed=lambda value: value == close,
        target_owner_closed=lambda pid, _, pin: pid == os.getpid() and pin == target_digest,
    )
    with pytest.raises(ValueError, match="evaluation_binding"):
        forecast.evaluate_jan5_fixed_half(
            tmp_path / "does-not-exist",
            replace(pins, session_basis_sha256="0" * 64),
            close,
            target,
            **kwargs,
        )
    result = forecast.evaluate_jan5_fixed_half(root, pins, close, target, **kwargs)
    assert result.status == "no_signal"
    assert result.model.growth == result.matched_gross_ew.growth == result.cash.growth == 0
