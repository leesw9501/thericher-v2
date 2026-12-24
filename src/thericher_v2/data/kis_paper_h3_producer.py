"""Produce fresh dated daily panel inputs consumed by H3 inference."""

import hashlib
from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, date, datetime
from pathlib import Path

import numpy as np

from thericher_v2.data.kis_paper_h3_capture import (
    _is_utc,
    _read_native,
    capture_h3_daily_panel_once,
)
from thericher_v2.data.kis_paper_h3_daily_panel import (
    DEC3_AS_OF,
    NET25_H3_AXIS,
    H3DailyPanelPlan,
)
from thericher_v2.execution.kis_market_data import KisPaperMarketDataConfig
from thericher_v2.execution.kis_paper_data_capture import CaptureReadiness, _safe_path
from thericher_v2.models.h3_publisher_input import H3InputBinding, write_h3_publisher_input

CAPTURE_OPENS_UTC = datetime(2026, 12, 3, 21, 30, tzinfo=UTC)
CAPTURE_CLOSES_UTC = datetime(2026, 12, 3, 21, 40, tzinfo=UTC)
INPUT_HARD_STOP_UTC = datetime(2026, 12, 3, 21, 45, tzinfo=UTC)
DECISION_UTC = datetime(2026, 12, 4, 14, 25, tzinfo=UTC)

NOV27_AS_OF = date(2026, 11, 27)
NOV27_CAPTURE_OPENS_UTC = datetime(2026, 11, 27, 18, 30, tzinfo=UTC)
NOV27_CAPTURE_CLOSES_UTC = datetime(2026, 11, 27, 18, 40, tzinfo=UTC)
NOV27_INPUT_HARD_STOP_UTC = datetime(2026, 11, 27, 18, 45, tzinfo=UTC)
NOV27_DECISION_UTC = datetime(2026, 11, 30, 14, 25, tzinfo=UTC)

JAN4_AS_OF = date(2027, 1, 4)
JAN4_CAPTURE_OPENS_UTC = datetime(2027, 1, 4, 21, 30, tzinfo=UTC)
JAN4_CAPTURE_CLOSES_UTC = datetime(2027, 1, 4, 21, 40, tzinfo=UTC)
JAN4_INPUT_HARD_STOP_UTC = datetime(2027, 1, 4, 21, 45, tzinfo=UTC)
JAN5_DECISION_UTC = datetime(2027, 1, 5, 14, 25, tzinfo=UTC)


@dataclass(frozen=True)
class H3ProducedInput:
    input_root: Path
    capture_state_path: Path
    binding: H3InputBinding
    ready_sha256: str


def produce_dec3_h3_publisher_input_once(
    *,
    market_root: Path,
    artifact_root: Path,
    input_root: Path,
    data_source_sha256: str,
    synthetic: bool,
    clock: Callable[[], datetime],
    owner_ready: Callable[[], CaptureReadiness],
    config_loader: Callable[[], KisPaperMarketDataConfig],
    prefix_features: Callable[..., tuple[np.ndarray, np.ndarray]],
    parse_input: Callable[..., tuple[dict, dict]],
    on_capture_closed: Callable[[str, datetime], None] | None = None,
    monotonic: Callable[[], float] | None = None,
    sleeper: Callable[[float], None] | None = None,
) -> H3ProducedInput:
    """Run the dated capture and return exact pins for the H3 input reader.

    The launcher must separately pin the current source, owned roots, runtime
    clock, owner probe, Paper config loader, feature kernel and consumer parser.
    Argument presence is not attestation. There is no default owner, credential
    lookup, historical DataREADY fallback or retry of an interrupted directory.
    An independently prebound target owner can receive the original capture
    digest and close time before H123 publication, never the native prices.
    """
    return _produce_h3_publisher_input_once(
        as_of=DEC3_AS_OF,
        opens=CAPTURE_OPENS_UTC,
        closes=CAPTURE_CLOSES_UTC,
        binding=H3InputBinding(data_source_sha256, DECISION_UTC, INPUT_HARD_STOP_UTC, synthetic),
        market_root=market_root,
        artifact_root=artifact_root,
        input_root=input_root,
        clock=clock,
        owner_ready=owner_ready,
        config_loader=config_loader,
        prefix_features=prefix_features,
        parse_input=parse_input,
        on_capture_closed=on_capture_closed,
        monotonic=monotonic,
        sleeper=sleeper,
    )


def produce_nov27_h3_publisher_input_once(
    *,
    market_root: Path,
    artifact_root: Path,
    input_root: Path,
    data_source_sha256: str,
    synthetic: bool,
    clock: Callable[[], datetime],
    owner_ready: Callable[[], CaptureReadiness],
    config_loader: Callable[[], KisPaperMarketDataConfig],
    prefix_features: Callable[..., tuple[np.ndarray, np.ndarray]],
    parse_input: Callable[..., tuple[dict, dict]],
    monotonic: Callable[[], float] | None = None,
    sleeper: Callable[[float], None] | None = None,
) -> H3ProducedInput:
    """Capture after the Nov 27 early close for the Nov 30 H3 input reader.

    The launcher pins the owner probe, Paper config loader and real consumer
    parser. No credential discovery, fallback or interrupted-run retry.
    """
    binding = H3InputBinding(
        data_source_sha256, NOV27_DECISION_UTC, NOV27_INPUT_HARD_STOP_UTC, synthetic
    )
    return _produce_h3_publisher_input_once(
        as_of=NOV27_AS_OF,
        opens=NOV27_CAPTURE_OPENS_UTC,
        closes=NOV27_CAPTURE_CLOSES_UTC,
        binding=binding,
        market_root=market_root,
        artifact_root=artifact_root,
        input_root=input_root,
        clock=clock,
        owner_ready=owner_ready,
        config_loader=config_loader,
        prefix_features=prefix_features,
        parse_input=parse_input,
        monotonic=monotonic,
        sleeper=sleeper,
    )


def produce_jan4_h3_publisher_input_once(
    *,
    market_root: Path,
    artifact_root: Path,
    input_root: Path,
    data_source_sha256: str,
    synthetic: bool,
    clock: Callable[[], datetime],
    owner_ready: Callable[[], CaptureReadiness],
    config_loader: Callable[[], KisPaperMarketDataConfig],
    prefix_features: Callable[..., tuple[np.ndarray, np.ndarray]],
    parse_input: Callable[..., tuple[dict, dict]],
    monotonic: Callable[[], float] | None = None,
    sleeper: Callable[[float], None] | None = None,
) -> H3ProducedInput:
    """Publish one fresh Jan4 MODP1 prefix for the Jan5 fixed-half forecast.

    Native capture must close before 21:40 UTC, reserving five minutes for
    parser readback and READY publication before 21:45 UTC. The launcher must
    prebind source, owner, roots, clock, Paper loader, original H123 transform
    and consumer parser, and qualify the regular-session basis and finality
    separately. This API does not discover credentials, adopt old input or
    retry interrupted custody.
    """
    binding = H3InputBinding(
        data_source_sha256, JAN5_DECISION_UTC, JAN4_INPUT_HARD_STOP_UTC, synthetic
    )
    return _produce_h3_publisher_input_once(
        as_of=JAN4_AS_OF,
        opens=JAN4_CAPTURE_OPENS_UTC,
        closes=JAN4_CAPTURE_CLOSES_UTC,
        binding=binding,
        market_root=market_root,
        artifact_root=artifact_root,
        input_root=input_root,
        clock=clock,
        owner_ready=owner_ready,
        config_loader=config_loader,
        prefix_features=prefix_features,
        parse_input=parse_input,
        monotonic=monotonic,
        sleeper=sleeper,
    )


def _produce_h3_publisher_input_once(
    *,
    as_of: date,
    opens: datetime,
    closes: datetime,
    binding: H3InputBinding,
    market_root: Path,
    artifact_root: Path,
    input_root: Path,
    clock: Callable[[], datetime],
    owner_ready: Callable[[], CaptureReadiness],
    config_loader: Callable[[], KisPaperMarketDataConfig],
    prefix_features: Callable[..., tuple[np.ndarray, np.ndarray]],
    parse_input: Callable[..., tuple[dict, dict]],
    monotonic: Callable[[], float] | None,
    sleeper: Callable[[float], None] | None,
    on_capture_closed: Callable[[str, datetime], None] | None = None,
) -> H3ProducedInput:
    if not all(
        callable(fn) for fn in (clock, owner_ready, config_loader, prefix_features, parse_input)
    ) or (on_capture_closed is not None and not callable(on_capture_closed)):
        raise ValueError("h3_producer_pinned_callables_required")

    now = clock()
    if not _is_utc(now) or not opens <= now < closes:
        raise ValueError("h3_producer_outside_capture_window")

    roots = (market_root, artifact_root, input_root)
    if any(not root.is_absolute() or _safe_path(root) != root or root.exists() for root in roots):
        raise ValueError("h3_producer_fresh_roots_required")
    if any(a.is_relative_to(b) for i, a in enumerate(roots) for j, b in enumerate(roots) if i != j):
        raise ValueError("h3_producer_roots_overlap")
    if not input_root.parent.is_dir():
        raise ValueError("h3_producer_input_parent_required")

    plan = H3DailyPanelPlan(NET25_H3_AXIS, as_of)
    capture = capture_h3_daily_panel_once(
        plan=plan,
        market_root=market_root,
        artifact_root=artifact_root,
        window_opens_utc=opens,
        window_closes_utc=closes,
        clock=clock,
        owner_ready=owner_ready,
        config_loader=config_loader,
        monotonic=monotonic,
        sleeper=sleeper,
    )
    state_path = artifact_root / "capture-state.json"

    def require_closed_state() -> None:
        raw = _read_native(artifact_root, str(state_path))
        if hashlib.sha256(raw).hexdigest() != capture.state_sha256:
            raise ValueError("h3_producer_capture_state_changed")

    def parse_with_custody(root: Path, **pins) -> tuple[dict, dict]:
        parsed = parse_input(root, **pins)
        require_closed_state()
        return parsed

    require_closed_state()
    if on_capture_closed is not None:
        on_capture_closed(capture.state_sha256, capture.closed_at)
        require_closed_state()
    ready_sha = write_h3_publisher_input(
        input_root,
        capture,
        binding=binding,
        clock=clock,
        prefix_features=prefix_features,
        parse_input=parse_with_custody,
    )
    require_closed_state()
    now = clock()
    if not _is_utc(now) or not capture.closed_at <= now < binding.hard_stop:
        raise ValueError("h3_producer_outside_input_window")
    return H3ProducedInput(input_root, state_path, binding, ready_sha)
