"""Fixed Jan5 H123-to-score bridge; the owner supplies only admitted input."""

import json
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from hashlib import sha256
from pathlib import Path
from types import MappingProxyType

import numpy as np

from thericher_v2.data.kis_paper_h3_capture import _read_native
from thericher_v2.data.kis_paper_h3_daily_panel import NET25_H3_AXIS
from thericher_v2.data.kis_paper_h3_producer import JAN4_INPUT_HARD_STOP_UTC
from thericher_v2.execution.kis_paper_data_capture import _safe_path
from thericher_v2.models.h3_publisher_input import H3InputBinding, read_h3_publisher_input
from thericher_v2.ops.h3_dec4_fixed_half_plan import _make_forward_for_keys
from thericher_v2.ops.h3_jan4_data_owner import Jan4DataResult, _bound_h123_contract
from thericher_v2.ops.h3_jan8_h3_target import Jan8TargetPins, read_jan8_h3_target
from thericher_v2.research import nov30_h3_checkpoint_loader as loader
from thericher_v2.research.prospective_h3_forecast import (
    _FIELDS,
    _json,
    _publish,
    _require_digest,
    _stage,
    _utc,
    _vector,
)
from thericher_v2.research.prospective_h3_replay import replay_jan5_h3_cohort

ROLE = "FUTURE_20270104_ASOF_20270105"
KEYS = tuple(f"20270105|{i:02d}" for i in range(17))
CONTEXT_CLOSE = datetime(2027, 1, 4, 21, tzinfo=UTC)
DECISION = datetime(2027, 1, 5, 14, 25, tzinfo=UTC)
OPENS = DECISION.replace(minute=12)
LAST_START = DECISION.replace(minute=13)
ENTRY = DECISION.replace(minute=30)
EXPIRY = ENTRY.replace(day=8)
RELEASE = EXPIRY.replace(hour=21, minute=45)
STUDY = "h3-fixed-half-forward-20270105-v1"


@dataclass(frozen=True)
class Jan5ForecastPins:
    forecast_source_sha256: str
    data_source_sha256: str
    data_owner_sha256: str
    data_ready_sha256: str
    parser_sha256: str
    session_basis_sha256: str
    synthetic: bool = False

    def __post_init__(self):
        members = asdict(self)
        if type(members.pop("synthetic")) is not bool:
            raise ValueError("jan5_fixed_half_pins")
        for pin in members.values():
            _require_digest(pin)


@dataclass(frozen=True)
class Jan5ForecastClose:
    source_sha256: str
    seal_sha256: str
    closed_at: datetime
    exit_code: int


@dataclass(frozen=True)
class Jan4InputClose:
    source_sha256: str
    result_sha256: str
    closure_sha256: str
    closed_at: datetime
    exit_code: int


def bind_closed_jan4_input(result, close, *, forecast_source_sha256, owner_closed):
    """Turn the authenticated Jan4 result and independently proved exit into Jan5 pins."""
    if not (
        type(result) is Jan4DataResult
        and type(close) is Jan4InputClose
        and type(close.exit_code) is int
        and close.exit_code == 0
        and _utc(close.closed_at)
        and CONTEXT_CLOSE < close.closed_at < JAN4_INPUT_HARD_STOP_UTC
        and close.source_sha256 == result.pins.evidence.data_source_sha256
        and close.result_sha256 == result.result_sha256
        and owner_closed(close) is True
    ):
        raise ValueError("jan5_jan4_owner_close")
    root = result.pins.input_root
    ready = _read_native(root, str(root / "READY.json"))
    if sha256(ready).hexdigest() != result.ready_sha256:
        raise ValueError("jan5_jan4_ready_digest")
    try:
        at = datetime.fromisoformat(json.loads(ready)["ready_at"])
    except (TypeError, ValueError, KeyError):
        raise ValueError("jan5_jan4_ready_clock") from None
    if not _utc(at) or not CONTEXT_CLOSE < at <= close.closed_at:
        raise ValueError("jan5_jan4_ready_clock")
    if owner_closed(close) is not True:
        raise ValueError("jan5_jan4_owner_close")
    return Jan5ForecastPins(
        forecast_source_sha256,
        close.source_sha256,
        close.closure_sha256,
        result.ready_sha256,
        result.pins.evidence.parser_sha256,
        result.pins.evidence.session_basis_sha256,
        result.pins.synthetic,
    )


def _identity(pins, started):
    return dict(
        study=STUDY,
        trade_authority=False,
        pins=asdict(pins),
        models=dict(SELF=asdict(loader.SELF_PIN), OLD60=asdict(loader.OLD60_PIN)),
        fit_sha256=loader.FIT_SHA256,
        input_adapter_sha256=loader._ADAPTER_SHA256,
        entry_io_sha256=loader._ENTRY_IO_SHA256,
        keys=KEYS,
        role=ROLE,
        decision_at=DECISION.isoformat(),
        entry_at=ENTRY.isoformat(),
        expiry_at=EXPIRY.isoformat(),
        started_at=started.isoformat(),
    )


def read_jan4_input_for_forecast(
    root, capture_state, pins, *, clock, validate_input=None, parser_source=None
):
    """Use the digest from admitted Jan4 owner evidence, never a found READY."""
    if type(pins) is not Jan5ForecastPins:
        raise ValueError("jan5_fixed_half_pins")
    if pins.synthetic:
        if not callable(validate_input) or parser_source is not None:
            raise ValueError("jan5_synthetic_parser")
    else:
        if validate_input is not None:
            raise ValueError("jan5_parser_source_required")
        validate_input = _bound_h123_contract(pins.parser_sha256, parser_source).validate_input
    return read_h3_publisher_input(
        root,
        capture_state,
        binding=H3InputBinding(
            pins.data_source_sha256, DECISION, JAN4_INPUT_HARD_STOP_UTC, pins.synthetic
        ),
        ready_sha256=pins.data_ready_sha256,
        clock=clock,
        validate_input=validate_input,
    )


def score_jan5_fixed_half(arrays, header, *, read_model_members, before_forward):
    """Prepare both immutable score vectors for the Jan5 forecast owner.

    The owner verifies native READY/closure, parser, time and one-attempt
    identity before calling and immediately before each CPU forward. The
    arrays must come from that input-only parser, not from a target reader.
    Returned scores are not a sealed forecast or evidence of owner closure.
    """
    if (
        header.get("role") != ROLE
        or (header.get("role_start"), header.get("role_stop")) != (0, 1)
        or set(arrays) != _FIELDS
        or any(
            not isinstance(value, np.ndarray) or value.dtype.hasobject for value in arrays.values()
        )
    ):
        raise ValueError("jan5_fixed_half_input_invalid")
    inputs = MappingProxyType(
        {
            name: np.frombuffer(a.tobytes(), dtype=a.dtype).reshape(a.shape)
            for name, a in arrays.items()
        }
    )
    if (
        inputs["key"].tolist() != list(KEYS)
        or inputs["context_close"].tolist() != [CONTEXT_CLOSE.isoformat()] * len(KEYS)
        or inputs["decision_at"].tolist() != [DECISION.isoformat()] * len(KEYS)
    ):
        raise ValueError("jan5_fixed_half_cohort_invalid")

    forward = _make_forward_for_keys(read_model_members(), KEYS)
    result = {}
    for name in ("SELF", "OLD60"):
        if before_forward(name) is not True:
            raise ValueError("jan5_fixed_half_owner_invalid")
        scores = forward(name, inputs)
        if type(scores) is not dict or tuple(scores) != KEYS:
            raise ValueError("jan5_fixed_half_output_order")
        result[name] = tuple(_vector(scores.values()))
    result["BLEND"] = tuple(
        0.5 * a + 0.5 * b for a, b in zip(result["SELF"], result["OLD60"], strict=True)
    )
    return result


def seal_jan5_fixed_half_forecast(
    destination: Path,
    pins: Jan5ForecastPins,
    *,
    clock,
    owner_ready,
    data_closure,
    read_input,
    read_model_members,
):
    """Create one research-only pre-open seal in an independently owned root.

    The launcher authenticates the owner, source/path, read-only intake and
    actual deadline. Its closure callback verifies the admitted Jan4 source,
    basis and exact READY evidence. The input callback runs the pinned H123
    parser for those same pins. The evaluator independently binds the returned
    digest and a successful complete owner exit before the seal is usable.
    """
    if type(pins) is not Jan5ForecastPins:
        raise ValueError("jan5_fixed_half_pins")
    last = OPENS

    def checked_clock(cutoff=DECISION):
        nonlocal last
        now = clock()
        if not _utc(now) or not last <= now < cutoff:
            raise ValueError("jan5_fixed_half_clock")
        if owner_ready() is not True or data_closure(pins) is not True:
            raise ValueError("jan5_fixed_half_evidence")
        last = now
        return now

    checked_clock(LAST_START)
    if not destination.is_absolute() or _safe_path(destination) != destination:
        raise ValueError("jan5_fixed_half_destination")
    destination.mkdir(exist_ok=False)
    identity = _identity(pins, checked_clock(LAST_START))
    attempt = _json(dict(identity, schema="JAN5_FIXED_HALF_H3_ATTEMPT_V1"))
    pending = destination / "ATTEMPT.pending"
    attempt_path = destination / "ATTEMPT.json"
    _stage(pending, attempt)
    checked_clock(LAST_START)
    _publish(pending, attempt_path)

    def admit(name):
        checked_clock(LAST_START if name == "SELF" else DECISION)
        return True

    arrays, header = read_input(pins)
    checked_clock(LAST_START)
    scores = score_jan5_fixed_half(
        arrays, header, read_model_members=read_model_members, before_forward=admit
    )
    raw = _json(
        dict(
            identity,
            schema="JAN5_FIXED_HALF_H3_FORECAST_V1",
            attempt_sha256=sha256(attempt).hexdigest(),
            sealed_at=checked_clock().isoformat(),
            **scores,
        )
    )
    pending = destination / "SEAL.pending"
    seal_path = destination / "SEAL.json"
    _stage(pending, raw)
    if _read_native(destination, str(attempt_path)) != attempt:
        raise ValueError("jan5_fixed_half_attempt_changed")
    checked_clock()
    _publish(pending, seal_path)
    if _read_native(destination, str(seal_path)) != raw:
        raise ValueError("jan5_fixed_half_seal_changed")
    checked_clock()
    return sha256(raw).hexdigest()


def read_jan5_fixed_half_seal(root: Path, pins, close, *, clock, owner_closed):
    """Return scores only after an independent owner and exact output join."""
    now = clock()
    if not (
        type(pins) is Jan5ForecastPins
        and type(close) is Jan5ForecastClose
        and type(close.exit_code) is int
        and close.exit_code == 0
        and close.source_sha256 == pins.forecast_source_sha256
        and _utc(close.closed_at)
        and OPENS <= close.closed_at < DECISION
        and _utc(now)
        and now >= RELEASE
        and owner_closed(close) is True
    ):
        raise ValueError("jan5_fixed_half_close")
    _require_digest(close.seal_sha256)
    attempt_path, seal_path = root / "ATTEMPT.json", root / "SEAL.json"
    attempt = _read_native(root, str(attempt_path))
    seal = _read_native(root, str(seal_path))
    if sha256(seal).hexdigest() != close.seal_sha256:
        raise ValueError("jan5_fixed_half_seal_digest")
    try:
        record = json.loads(seal)
        started = datetime.fromisoformat(record["started_at"])
        sealed = datetime.fromisoformat(record["sealed_at"])
        own, old = (_vector(record[key]) for key in ("SELF", "OLD60"))
    except (ValueError, KeyError, TypeError, OverflowError):
        raise ValueError("jan5_fixed_half_seal_format") from None
    if not (
        _utc(started)
        and _utc(sealed)
        and OPENS <= started < LAST_START
        and started <= sealed <= close.closed_at
    ):
        raise ValueError("jan5_fixed_half_seal_clock")
    identity = _identity(pins, started)
    blend = tuple(0.5 * a + 0.5 * b for a, b in zip(own, old, strict=True))
    if attempt != _json(dict(identity, schema="JAN5_FIXED_HALF_H3_ATTEMPT_V1")) or seal != _json(
        dict(
            identity,
            schema="JAN5_FIXED_HALF_H3_FORECAST_V1",
            attempt_sha256=sha256(attempt).hexdigest(),
            sealed_at=sealed.isoformat(),
            SELF=own,
            OLD60=old,
            BLEND=blend,
        )
    ):
        raise ValueError("jan5_fixed_half_seal_binding")
    if (
        owner_closed(close) is not True
        or _read_native(root, str(attempt_path)) != attempt
        or _read_native(root, str(seal_path)) != seal
    ):
        raise ValueError("jan5_fixed_half_seal_changed")
    return blend


def evaluate_jan5_fixed_half(
    forecast_root,
    forecast_pins,
    forecast_close,
    target_pins,
    *,
    target_prebind_sha256,
    target_owner_sha256,
    forecast_owner_closed,
    target_owner_closed,
    reader_ready,
    clock,
):
    """Score the precommitted cohort; host owns the protected once-only claim."""
    if (
        type(forecast_pins) is not Jan5ForecastPins
        or type(target_pins) is not Jan8TargetPins
        or forecast_pins.synthetic
        or forecast_pins.session_basis_sha256 != target_pins.session_basis_sha256
        or reader_ready() is not True
    ):
        raise ValueError("jan5_fixed_half_evaluation_binding")
    scores = read_jan5_fixed_half_seal(
        forecast_root,
        forecast_pins,
        forecast_close,
        clock=clock,
        owner_closed=forecast_owner_closed,
    )
    marks = read_jan8_h3_target(
        target_pins,
        prebind_sha256=target_prebind_sha256,
        data_owner_sha256=target_owner_sha256,
        data_owner_closed=target_owner_closed,
        reader_ready=reader_ready,
        clock=clock,
    )
    if reader_ready() is not True:
        raise ValueError("jan5_fixed_half_evaluation_binding")
    return replay_jan5_h3_cohort(
        marks,
        forecast_symbols=tuple(symbol for symbol, _ in NET25_H3_AXIS[: len(KEYS)]),
        blend_scores=scores,
    )
