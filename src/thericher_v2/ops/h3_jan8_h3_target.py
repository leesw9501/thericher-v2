"""Capture custody and target-only readout for the Jan 5-8 fixed-half cohort."""

import os
import re
from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import ClassVar

from thericher_v2.data.kis_paper_h3_capture import H3DailyCapture, _private_root_identity
from thericher_v2.data.kis_paper_h3_daily_panel import NET25_H3_AXIS, H3DailyPanelPlan
from thericher_v2.execution.kis_paper_data_capture import _safe_path
from thericher_v2.execution.paper_peer_visit import process_start
from thericher_v2.ops import h3_dec9_fixed_half_target as proof
from thericher_v2.ops.h3_dec9_fixed_half_capture import ChildCreator, RootCreator, _members
from thericher_v2.research.prospective_h3_marks import (
    _JAN5_INTERVAL,
    ProspectiveH3Marks,
    project_jan5_h3_marks,
)
from thericher_v2.research.prospective_h3_target_custody import _digest, _json, _sha

ENTRY_OPEN = datetime(2027, 1, 5, 14, 30, tzinfo=UTC)
CAPTURE_OPENS = datetime(2027, 1, 8, 21, 30, tzinfo=UTC)
CAPTURE_CLOSES = RELEASE_AT = datetime(2027, 1, 8, 21, 45, tzinfo=UTC)
PUBLICATION_HARD_STOP = datetime(2027, 1, 8, 21, 50, tzinfo=UTC)
_PROOF = proof._TargetProof(
    "JAN8_H3_TARGET_CUSTODY_V1",
    _JAN5_INTERVAL,
    RELEASE_AT,
    "H3_JAN8_OWNER_CLOSED_V1",
    "H3_JAN8_DATA_ATTEMPT_V1",
    "H3_JAN8_TARGET_PIN_V1",
    project_jan5_h3_marks,
    require_marker_elapsed=True,
    bind_session_basis=True,
)


@dataclass(frozen=True)
class Jan8TargetPins:
    """Retain the digest independently before opening any cohort market payload."""

    owner: str
    source_sha256: str
    attempt_sha256: str
    session_basis_sha256: str
    data_root: Path
    market_root: Path
    prebound_at: datetime
    seal_before: datetime
    release_at: datetime = RELEASE_AT
    capture_opens: ClassVar[datetime] = CAPTURE_OPENS
    capture_closes: ClassVar[datetime] = CAPTURE_CLOSES

    @property
    def prebind_sha256(self) -> str:
        return self._prebind(H3DailyPanelPlan(NET25_H3_AXIS, _JAN5_INTERVAL.expiry))

    def _prebind(self, plan):
        return proof._target_prebind(self, plan, _PROOF, self._valid_clocks)

    def _valid_clocks(self, close):
        return (
            self.prebound_at < ENTRY_OPEN < close < CAPTURE_OPENS
            and CAPTURE_CLOSES <= self.seal_before <= PUBLICATION_HARD_STOP
            and self.release_at >= RELEASE_AT
        )


def write_jan8_h3_capture(
    pins: Jan8TargetPins,
    *,
    prebind_sha256: str,
    capture_once: Callable[[H3DailyPanelPlan, ChildCreator, Callable[[], None]], H3DailyCapture],
    create_root: RootCreator,
    owner_ready: Callable[[], bool],
    clock: Callable[[], datetime],
) -> str:
    """Surround one synchronous native capture; return only its completion marker digest.

    The owner callback must attest the actual source, regular-session MODP1 basis
    and finality, delegated process and isolated roots without forecast mounts.
    Supply the native capture bound to these exact roots/window and effect-time
    checks. The protected creator registers fresh roots exclusively. This wrapper
    neither loads credentials nor opens native pages. A created run consumes the
    attempt even on failure; the completion marker does not prove owner exit.
    """
    if (
        type(pins) is not Jan8TargetPins
        or not _digest(prebind_sha256)
        or not all(map(callable, (capture_once, create_root, owner_ready, clock)))
    ):
        raise ValueError("jan8_capture_binding")
    plan = H3DailyPanelPlan(NET25_H3_AXIS, _JAN5_INTERVAL.expiry)
    if pins._prebind(plan) != prebind_sha256:
        raise ValueError("jan8_capture_prebind")

    data, market = pins.data_root, pins.market_root
    run = data / "run"
    capture, owner, target = (run / name for name in ("capture", "owner", "target"))
    source = data / "source/SOURCE.json"
    state = capture / "capture-state.json"
    pid = os.getpid()
    last = CAPTURE_OPENS
    roots = (("run", run), ("market", market), ("capture", capture))
    registered = {}
    watched = {}

    def verify_roots():
        if any(_private_root_identity(path) != fp for path, fp in registered.items()):
            raise ValueError("jan8_capture_root_changed")

    def time_check(deadline):
        nonlocal last
        now = clock()
        if not proof._utc(now) or not last <= now < deadline:
            raise ValueError("jan8_capture_clock")
        last = now
        return now

    def gate(deadline):
        time_check(deadline)
        if process_start(pid) != birth or owner_ready() is not True:
            raise ValueError("jan8_capture_owner")
        verify_roots()
        return time_check(deadline)

    def create(path):
        index = len(registered)
        if index >= len(roots) or path != roots[index][1]:
            raise ValueError("jan8_capture_root_registration")
        gate(CAPTURE_CLOSES)
        try:
            accepted = create_root(roots[index][0], path)
        except Exception:
            raise ValueError("jan8_capture_root_registration") from None
        if accepted is not True:
            raise ValueError("jan8_capture_root_registration")
        registered[path] = _private_root_identity(path)
        gate(CAPTURE_CLOSES)
        return True

    def observe(path, digest, limit):
        fp = proof._fingerprint(path)
        raw = proof._bounded_read(path, limit, fp)
        binding = (digest, limit, fp)
        if _sha(raw) != digest or watched.setdefault(path, binding) != binding:
            raise ValueError("jan8_capture_changed")
        return raw

    def write(path, **record):
        raw = _json(record)
        if _safe_path(path) != path or not 0 < len(raw) <= proof._META_LIMIT:
            raise ValueError("jan8_capture_path")
        with path.open("xb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        digest = _sha(raw)
        observe(path, digest, proof._META_LIMIT)
        return digest

    def verify_metadata():
        for path, (digest, limit, _) in watched.items():
            observe(path, digest, limit)

    try:
        time_check(CAPTURE_CLOSES)
        birth = process_start(pid)
        if not (
            type(birth) is str
            and re.fullmatch(r"win-filetime:[0-9]{18}", birth)
            and proof._ticks(CAPTURE_OPENS) <= int(birth.split(":")[1]) <= proof._ticks(last)
            and 0 < pid < 2**32
        ):
            raise ValueError("jan8_capture_process")
        started = gate(CAPTURE_CLOSES)
        if any(_safe_path(path) != path or path.exists() for path in (run, market)):
            raise ValueError("jan8_capture_fresh_scope")
        observe(source, pins.source_sha256, proof._NATIVE_LIMIT)
        create(run)
        owner.mkdir()
        attempt_sha = write(
            owner / "ATTEMPT.json",
            schema=_PROOF.attempt_schema,
            owner=pins.owner,
            launch_attempt_sha256=pins.attempt_sha256,
            source_sha256=pins.source_sha256,
            target_prebind_sha256=prebind_sha256,
            started_at=started.isoformat(),
            pid=pid,
            synthetic=False,
            roots=[str(path) for path in (market, capture, target, owner)],
        )
        verify_metadata()
        dispatched = gate(CAPTURE_CLOSES)

        def require_capture_ready():
            gate(CAPTURE_CLOSES)

        result = capture_once(plan, create, require_capture_ready)
        returned = gate(pins.seal_before)
        if not (
            len(registered) == len(roots)
            and type(result) is H3DailyCapture
            and _digest(result.state_sha256)
            and proof._utc(result.closed_at)
            and dispatched <= result.closed_at < CAPTURE_CLOSES
            and result.closed_at <= returned
            and result.panel.plan == plan
        ):
            raise ValueError("jan8_capture_result")
        raw = observe(state, result.state_sha256, proof._NATIVE_LIMIT)
        pages = proof._capture_members(raw, pins, plan, dispatched, result.closed_at)
        market_before, capture_before = _members(market), _members(capture)
        names = market_before[1]
        if (
            "owner.lock.d" in names
            or {name for name in names if name.endswith(".native.json")}
            != {path.name for path, _ in pages}
            or capture_before[1] != {state.name}
        ):
            raise ValueError("jan8_capture_membership")
        page_ids = {path: proof._fingerprint(path) for path, _ in pages}
        if any(not 0 < fp[2] <= proof._NATIVE_LIMIT for fp in page_ids.values()):
            raise ValueError("jan8_capture_page_size")

        sealed = gate(pins.seal_before)
        target.mkdir()
        captured = result.closed_at.isoformat()
        custody_sha = write(
            target / "TARGET-CUSTODY.json",
            schema=_PROOF.schema,
            cohort=[day.isoformat() for day in _JAN5_INTERVAL],
            prebind_sha256=prebind_sha256,
            session_basis_sha256=pins.session_basis_sha256,
            capture_state_sha256=result.state_sha256,
            capture_closed_at=captured,
            sealed_at=sealed.isoformat(),
        )
        gate(pins.seal_before)
        write(
            owner / "TARGET-PIN.json",
            schema=_PROOF.pin_schema,
            attempt_record_sha256=attempt_sha,
            prebind_sha256=prebind_sha256,
            capture_state_sha256=result.state_sha256,
            capture_closed_at=captured,
            target_custody_sha256=custody_sha,
        )

        def verify():
            verify_metadata()
            if (
                any(proof._fingerprint(path) != fp for path, fp in page_ids.items())
                or _members(market) != market_before
                or _members(capture) != capture_before
                or _members(owner)[1] != {"ATTEMPT.json", "TARGET-PIN.json"}
                or _members(target)[1] != {"TARGET-CUSTODY.json"}
            ):
                raise ValueError("jan8_capture_changed")

        verify()
        closed = gate(pins.seal_before)
        digest = write(
            run / "OWNER-CLOSED.json",
            schema=_PROOF.owner_schema,
            source_sha256=pins.source_sha256,
            attempt_sha256=attempt_sha,
            native_start=birth,
            closed_at=closed.isoformat(),
            target_status="pinned",
            target_custody_sha256=custody_sha,
        )
        verify()
        gate(pins.seal_before)
        return digest
    except OSError:
        raise ValueError("jan8_capture_io") from None


def read_jan8_h3_target(
    pins: Jan8TargetPins,
    *,
    prebind_sha256: str,
    data_owner_sha256: str,
    data_owner_closed: Callable[[int, str, str], bool],
    reader_ready: Callable[[], bool],
    clock: Callable[[], datetime],
) -> ProspectiveH3Marks:
    """Return OPEN4/CLOSE3 only after release and independent exact owner closure.

    The readiness probe attests one-shot authority, source/basis/finality,
    network-disabled read-only source and target access, no forecast mounts and
    no active or unknown custody writers. Local records establish none of those
    facts. This does not evaluate a forecast or read wire bodies.
    The evaluator must independently match these pins' session_basis_sha256
    to the admitted Jan5 forecast pins before joining marks and forecasts.
    """
    if type(pins) is not Jan8TargetPins:
        raise ValueError("jan8_target_binding")
    return proof._read_fixed_half_target(
        pins,
        _PROOF,
        prebind_sha256=prebind_sha256,
        data_owner_sha256=data_owner_sha256,
        data_owner_closed=data_owner_closed,
        reader_ready=reader_ready,
        clock=clock,
    )
