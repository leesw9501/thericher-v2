"""Wire the pinned H20 read-only native transport to the Dec1 phase reader."""

import ast
import os
import time
from dataclasses import dataclass
from datetime import UTC, datetime
from hashlib import file_digest, sha256
from pathlib import Path
from types import ModuleType

from thericher_v2.execution.paper_peer_visit import _new, _read, ordinary
from thericher_v2.ops.h3_dec4_scheduler_provider import _file_stamp, _open_locked, _path_stamp
from thericher_v2.ops.h20_phase_exit_boundary import prove_h20_exit_read_boundary
from thericher_v2.ops.h20_phase_host import (
    HARD_STOP,
    LAST_START,
    OPENS,
    _invoke_h20_read,
    _need,
    _strict_json,
    invoke_h20_phase_window,
)
from thericher_v2.ops.h20_phase_owner_probe import prove_h20_exit_outer_owner_closed
from thericher_v2.ops.h20_phase_web_census import bind_h20_web_census

_ROOT = Path(
    "D:/thericher-v2/model-artifacts/execution/"
    "current-h20-after-entry-read-worker-preparation-20261031-v1"
)
_SOURCES = {
    "transport-r2/transport.py": "75a0e1ad032bf95b4a3a2c6756467d2e86cf56e71a269d42cec8507f6ad0bcd8",
    "transport-r2/metadata_binding.py": (
        "f3e5a63252bc24b04883fb37b08b54859f672a45ecaf8adcd328b24a4d5cd852"
    ),
    "qualification-r3/qualify.py": (
        "2a1dff8a24f49d993fc3c47cfcbf6d1d6ea21642c9c5817751f4169d7dd97c4b"
    ),
}
_PHASES = ("before_create", "before_start", "before_read", "after_read", "after_remove")
_H20_READ_ROOT = _ROOT.parent / "h20-dec1-phase-v2-code-20261126-v1"
_BINDING_PIN = "876d701e905550d156bdb0f9a36a96b66d109a4411416a4365e7d4af65bacff3"
_GUEST_PIN = "1caa137e525fbfa45867e020132ea01c0705ad140f3a3b56f49a519a6dc6219f"
_PWSH = "C:/Program Files/PowerShell/7/pwsh.exe"
_PWSH_ORIGINAL = "2a6769a3330dc1084d0154bfde7d164ab750ca7f700f313f9d417c1be78b2233"
_PWSH_SIGNED_REPLACEMENT = "d654a4b483453f5dde56c8529100387e3996023dce1c4b414156fdc0cc44b734"


def _native_sources():
    sources = {}
    for member, expected in _SOURCES.items():
        path = _ROOT / member
        data = _read(path)[0]
        _need(sha256(data).hexdigest() == expected)
        sources[member] = (path, data)

    def module(member):
        path, data = sources[member]
        scope = ModuleType("h20_phase_native")
        scope.__file__ = str(path)
        exec(compile(data, str(path), "exec"), vars(scope))
        return scope

    path, data = sources["qualification-r3/qualify.py"]
    names = {"BoundedTransport", "share_deadline"}
    body = [
        node
        for node in ast.parse(data).body
        if isinstance(node, (ast.ClassDef, ast.FunctionDef)) and node.name in names
    ]
    _need({node.name for node in body} == names and len(body) == len(names))
    native = {"transport": module("transport-r2/transport.py")}
    exec(compile(ast.Module(body, []), str(path), "exec"), native)
    return (
        module("transport-r2/metadata_binding.py").configure,
        native["BoundedTransport"],
        native["share_deadline"],
    )


def _utc_now():
    return datetime.now(UTC)


class _Dec1Deadline:
    def __init__(self, *, opens=OPENS, last_start=LAST_START, hard_stop=HARD_STOP):
        now = _utc_now()
        _need(opens <= now < last_start)
        self.started = time.monotonic()
        self.hard_stop = hard_stop
        self.absolute = self.started + (hard_stop - now).total_seconds()

    def remaining(self, cleanup=False):
        reserve = 0 if cleanup else 30
        value = min(
            self.started + 180 - reserve - time.monotonic(),
            self.absolute - reserve - time.monotonic(),
            (self.hard_stop - _utc_now()).total_seconds() - reserve,
        )
        if value <= 0:
            raise TimeoutError("H20_PHASE_NATIVE_DEADLINE")
        return value


def run_h20_phase_transport(*, binding, out, entry_file, entry_sha256, guest_sha256, image):
    """Run only from a protected one-shot caller with separately pinned binding.

    The caller supplies the protected output claim and publication.
    The pinned outer probe is not replaceable by a caller claim.
    Current custody is rechecked by native admission. Do not
    feed this function the old November actual binding.
    Returns the categorical DTO, five admissions and joined process facts.
    """
    deadline = _Dec1Deadline()
    entry_file = Path(entry_file)
    entry_snapshot = _read(entry_file)
    _need(sha256(entry_snapshot[0]).hexdigest() == entry_sha256)
    out = Path(out)
    ordinary(out)
    _need(out.is_dir() and not any(out.iterdir()))

    def owner_closed(task, pid):
        return prove_h20_exit_outer_owner_closed(task, pid, timeout=min(8, deadline.remaining()))

    _need(prove_h20_exit_read_boundary(owner_closed=owner_closed) is True)
    return _run_exact_transport(
        binding=binding,
        out=out,
        entry_file=entry_file,
        entry_snapshot=entry_snapshot,
        entry_sha256=entry_sha256,
        guest_sha256=guest_sha256,
        image=image,
        deadline=deadline,
        invoke=lambda **kw: invoke_h20_phase_window(at=_utc_now(), **kw),
    )


@dataclass(frozen=True)
class CurrentH20ReadWindow:
    opens: datetime
    last_start: datetime
    hard_stop: datetime

    def __post_init__(self):
        stamps = (self.opens, self.last_start, self.hard_stop)
        _need(all(type(t) is datetime and t.tzinfo is UTC for t in stamps))
        _need(
            HARD_STOP <= self.opens < self.last_start < self.hard_stop
            and (self.last_start - self.opens).total_seconds() <= 60
            and (self.hard_stop - self.opens).total_seconds() <= 240
        )


def run_current_h20_read(*, window, run, entry_file, entry_sha256, owner_ready):
    """Separate bounded read-only attempt for the original H20 custody identity.

    The protected launcher authenticates this actual source, the fresh window
    and the absent run root. Its independent callback attests current relevant
    ownership/exclusion held throughout the operation, including detached actors
    and aliases. Its callback must validate that held exclusion, not sample
    a potentially stale actor list. Scheduler
    readiness and missing past receipts are not admissible evidence. The
    native five-phase census, guest stability and result checks still apply.
    This returns retained ledger evidence, not current broker balances or
    an independently protected publication. It grants no write or sell rights.
    """
    _need(type(window) is CurrentH20ReadWindow and callable(owner_ready))
    deadline = _Dec1Deadline(
        opens=window.opens, last_start=window.last_start, hard_stop=window.hard_stop
    )
    source = _read(_H20_READ_ROOT / "DEC1-BINDING-CANDIDATE.json")[0]
    _need(sha256(source).hexdigest() == _BINDING_PIN)
    binding = _strict_json(source)
    _need(binding["reader_source"]["sha256"] == _GUEST_PIN)
    headroom_ref = binding["headroom_source"]
    headroom_raw = _read(Path(headroom_ref["path"]))[0]
    _need(sha256(headroom_raw).hexdigest() == headroom_ref["sha256"])
    image = _strict_json(headroom_raw)["image"]
    powershell = Path(_PWSH)
    entry_file, run = Path(entry_file), Path(run)
    entry_snapshot = _read(entry_file)
    _need(sha256(entry_snapshot[0]).hexdigest() == entry_sha256)
    pwsh_stamp = _path_stamp(powershell)
    with _open_locked(powershell) as pwsh_handle:
        _need(
            _file_stamp(os.fstat(pwsh_handle.fileno())) == pwsh_stamp
            and file_digest(pwsh_handle, "sha256").hexdigest() == _PWSH_SIGNED_REPLACEMENT
        )

        def ready():
            return (
                _path_stamp(powershell) == pwsh_stamp
                and _read(entry_file) == entry_snapshot
                and owner_ready() is True
            )

        ordinary(run)
        _need(run.is_absolute() and ready() and _utc_now() < window.last_start)
        run.mkdir(mode=0o700, exist_ok=False)
        _new(run / "ATTEMPT", b"CURRENT_H20_READ_ATTEMPT_CONSUMED\n")
        out = run / "native"
        out.mkdir(mode=0o700, exist_ok=False)

        def bind_runtime(configured):
            current = configured.namespace["SOURCE"]
            _need(Path(current["pwsh"]) == powershell)
            _need(current["host_members"].get(_PWSH) == _PWSH_ORIGINAL and ready())
            current["host_members"][_PWSH] = _PWSH_SIGNED_REPLACEMENT

        def invoke(*, admission_ready, **kwargs):
            def before_start():
                return admission_ready() and _utc_now() < window.last_start

            return _invoke_h20_read(admission_ready=before_start, **kwargs)

        return _run_exact_transport(
            binding=binding,
            out=out,
            entry_file=entry_file,
            entry_snapshot=entry_snapshot,
            entry_sha256=entry_sha256,
            guest_sha256=_GUEST_PIN,
            image=image,
            deadline=deadline,
            invoke=invoke,
            owner_ready=ready,
            configure_runtime=bind_runtime,
        )


def _run_exact_transport(
    *,
    binding,
    out,
    entry_file,
    entry_snapshot,
    entry_sha256,
    guest_sha256,
    image,
    deadline,
    invoke,
    owner_ready=None,
    configure_runtime=None,
):
    deadline.remaining()
    configure, bounded_transport, share_deadline = _native_sources()
    configured = configure(binding, out, entry_file)
    bind_h20_web_census(configured, binding)
    if configure_runtime is not None:
        configure_runtime(configured)
    namespace = configured.namespace
    _need(namespace["SOURCE"]["image"] == image)
    deadline.remaining()
    evidence = []
    caller = None

    def fresh(**kwargs):
        nonlocal caller
        phase = kwargs["phase"]
        deadline.remaining(cleanup=phase == "after_remove")
        _need(len(evidence) < len(_PHASES) and phase == _PHASES[len(evidence)])
        _need(owner_ready is None or owner_ready() is True)
        deadline.remaining(cleanup=phase == "after_remove")
        _need(configured.fresh(**kwargs) is True)
        _need(owner_ready is None or owner_ready() is True)
        deadline.remaining(cleanup=phase == "after_remove")
        path = out / ("CAPABILITY-" + phase + ".json")
        receipt = _read(path)[0]
        _need(_strict_json(receipt)["status"] == "NO_CURRENT_PRIVATE_CUSTODY_WRITER_OBSERVED")
        identity = namespace["PHASES"][-1]["exact_own"]
        _need(
            identity["source_sha256"] == entry_sha256
            and identity["origin"] == "actual_source_caller_not_OS_scheduler_proof"
        )
        key = (identity["pid"], identity["created_filetime"], identity["argv_sha256"])
        _need(caller is None or caller == key)
        caller = key
        evidence.append(
            dict(
                phase=phase,
                verdict=dict(
                    path=str(path), bytes=len(receipt), sha256=sha256(receipt).hexdigest()
                ),
                actual_caller=dict(identity),
            )
        )
        return True

    instance = bounded_transport(
        namespace["JOB"], binding["sanitized_environment"], fresh, deadline
    )
    share_deadline(configured, instance)
    result = invoke(
        source_sha256=guest_sha256,
        image=image,
        mounts=binding["mounts"],
        transport=instance.invoke,
        admission_ready=lambda: (
            _read(entry_file) == entry_snapshot
            and deadline.remaining() > 0
            and (owner_ready is None or owner_ready() is True)
        ),
    )
    deadline.remaining(cleanup=True)
    _need(_read(entry_file) == entry_snapshot and (owner_ready is None or owner_ready() is True))
    deadline.remaining(cleanup=True)
    _need(
        len(evidence) == len(_PHASES)
        and instance.cid_absent is True
        and instance.jobs
        and all(j["exit"] == 0 and j["active"] == 0 and j["closed"] is True for j in instance.jobs)
    )
    return result, dict(status="PASS", CID_absent=True, Jobs=instance.jobs, admissions=evidence)
