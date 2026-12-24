import json
import os
from datetime import UTC, datetime, timedelta
from hashlib import sha256
from types import SimpleNamespace

import pytest

from thericher_v2.ops import h20_phase_transport as transport


def test_retained_sources_load_without_launch():
    if not transport._ROOT.is_dir():
        pytest.skip("pinned native H20 transport not retained on this host")
    configure, bounded, share = transport._native_sources()
    assert configure.__name__ == "configure"
    assert bounded.__mro__[1].__name__ == "Transport"
    assert share.__name__ == "share_deadline"


def test_deadline_no_early_or_late_start_and_cleanup_has_own_reserve(monkeypatch):
    now = transport.LAST_START - timedelta(seconds=1)
    elapsed = 100.0
    monkeypatch.setattr(transport, "_utc_now", lambda: now)
    monkeypatch.setattr(transport.time, "monotonic", lambda: elapsed)
    bound = transport._Dec1Deadline()
    elapsed += 149.5
    assert bound.remaining() == 0.5
    elapsed += 1
    with pytest.raises(TimeoutError):
        bound.remaining()
    assert bound.remaining(cleanup=True) == 29.5
    # A forward wall-clock correction cannot let even cleanup keep running.
    now = transport.HARD_STOP
    with pytest.raises(TimeoutError):
        bound.remaining(cleanup=True)
    for outside_window in (transport.OPENS - timedelta(seconds=1), transport.LAST_START):
        now = outside_window
        with pytest.raises(ValueError, match="H20_PHASE_HOST_UNQUALIFIED"):
            transport._Dec1Deadline()


@pytest.mark.parametrize(
    "fault", [None, "denied", "wrong_caller", "wrong_phase", "cid", "job", "exit_unlinked"]
)
def test_transport_returns_only_on_complete_native_chain(monkeypatch, tmp_path, fault):
    monkeypatch.setattr(transport, "_utc_now", lambda: transport.OPENS)
    entry = tmp_path / "entry.py"
    entry.write_bytes(b"pinned invented source")
    pin = sha256(entry.read_bytes()).hexdigest()
    output = tmp_path / "out"
    output.mkdir()
    starts = []
    namespace = dict(SOURCE={"image": "image"}, JOB=object(), PHASES=[])

    def census(phase, **kwargs):
        path = output / ("CAPABILITY-" + phase + ".json")
        path.write_text(
            json.dumps(
                {
                    "status": "UNKNOWN"
                    if fault == "denied"
                    else "NO_CURRENT_PRIVATE_CUSTODY_WRITER_OBSERVED"
                }
            ),
            encoding="ascii",
        )
        identity = dict(
            source_sha256=pin,
            origin="actual_source_caller_not_OS_scheduler_proof",
            pid=1,
            created_filetime=3 if fault == "wrong_caller" and phase == "before_read" else 2,
            argv_sha256="d" * 64,
        )
        namespace["PHASES"].append({"exact_own": identity})
        return True

    class Native:
        def __init__(self, job, env, fresh, deadline):
            assert job is namespace["JOB"]
            self.fresh = fresh
            self.cid_absent = fault != "cid"
            self.jobs = [dict(exit=0, active=0, closed=fault != "job")]

        def invoke(self, *_):
            starts.append(True)
            phases = transport._PHASES if fault != "wrong_phase" else transport._PHASES[::-1]
            for phase in phases:
                assert self.fresh(phase=phase, cid=None, mounts=[], children=[]) is True
            return {"invented": True}

    def configure(binding, out, entry_file):
        assert fault != "exit_unlinked"
        assert out == output and entry_file == entry
        return SimpleNamespace(namespace=namespace, fresh=census)

    monkeypatch.setattr(transport, "_native_sources", lambda: (configure, Native, lambda *_: None))
    monkeypatch.setattr(transport, "bind_h20_web_census", lambda *_: None)
    monkeypatch.setattr(
        transport,
        "prove_h20_exit_read_boundary",
        lambda *, owner_closed: owner_closed(transport.prove_h20_exit_read_boundary, 123),
    )
    monkeypatch.setattr(
        transport,
        "prove_h20_exit_outer_owner_closed",
        lambda _task, pid, *, timeout: pid == 123 and 0 < timeout <= 8 and fault != "exit_unlinked",
    )
    monkeypatch.setattr(
        transport,
        "invoke_h20_phase_window",
        lambda **kw: kw["transport"]() if kw["admission_ready"]() else pytest.fail("source"),
    )

    def run():
        return transport.run_h20_phase_transport(
            binding=dict(mounts=[], sanitized_environment={}),
            out=output,
            entry_file=entry,
            entry_sha256=pin,
            guest_sha256="guest",
            image="image",
        )

    if fault is not None:
        with pytest.raises(ValueError, match="H20_PHASE_HOST_UNQUALIFIED"):
            run()
    else:
        result, closed = run()
        assert result == {"invented": True}
        assert closed["status"] == "PASS"
        assert [r["phase"] for r in closed["admissions"]] == list(transport._PHASES)
    assert starts == ([] if fault == "exit_unlinked" else [True])


@pytest.fixture
def current(monkeypatch, tmp_path):
    now = datetime(2026, 12, 24, 10, 55, tzinfo=UTC)
    monkeypatch.setattr(transport, "_utc_now", lambda: now)
    monkeypatch.setattr(transport, "_H20_READ_ROOT", tmp_path)
    headroom = tmp_path / "headroom.json"
    headroom.write_text('{"image":"invented"}', encoding="ascii")
    binding = tmp_path / "DEC1-BINDING-CANDIDATE.json"
    binding.write_text(
        json.dumps(
            dict(
                reader_source={"sha256": transport._GUEST_PIN},
                headroom_source={
                    "path": str(headroom),
                    "sha256": sha256(headroom.read_bytes()).hexdigest(),
                },
            )
        ),
        encoding="ascii",
    )
    monkeypatch.setattr(transport, "_BINDING_PIN", sha256(binding.read_bytes()).hexdigest())
    exe = tmp_path / "pwsh.exe"
    exe.write_bytes(b"invented signed shell")
    if os.name != "nt":
        monkeypatch.setattr(transport, "_open_locked", lambda path: path.open("rb"))
    monkeypatch.setattr(transport, "_PWSH", str(exe))
    monkeypatch.setattr(transport, "_PWSH_SIGNED_REPLACEMENT", sha256(exe.read_bytes()).hexdigest())
    entry = tmp_path / "entry.py"
    entry.write_bytes(b"pinned entry")
    window = transport.CurrentH20ReadWindow(
        now, now + timedelta(seconds=30), now + timedelta(minutes=3)
    )
    return dict(
        window=window,
        run=tmp_path / "run",
        entry_file=entry,
        entry_sha256=sha256(entry.read_bytes()).hexdigest(),
        owner_ready=lambda: True,
    )


def test_current_attempt_reuses_same_guest_and_does_not_use_expired_owner(current, monkeypatch):
    def invoke(**kw):
        assert callable(kw["invoke"])
        assert kw["guest_sha256"] == transport._GUEST_PIN
        assert kw["owner_ready"]() is True
        assert kw["out"].name == "native"
        source = {
            "pwsh": transport._PWSH,
            "host_members": {transport._PWSH: transport._PWSH_ORIGINAL},
        }
        kw["configure_runtime"](SimpleNamespace(namespace={"SOURCE": source}))
        assert source["host_members"] == {transport._PWSH: transport._PWSH_SIGNED_REPLACEMENT}
        return {"invented": True}, {"status": "PASS"}

    monkeypatch.setattr(transport, "_run_exact_transport", invoke)
    monkeypatch.setattr(
        transport, "prove_h20_exit_read_boundary", lambda **_: pytest.fail("legacy")
    )
    assert transport.run_current_h20_read(**current)[1] == {"status": "PASS"}
    assert (current["run"] / "ATTEMPT").is_file()
    with pytest.raises(FileExistsError):
        transport.run_current_h20_read(**current)


@pytest.mark.parametrize("failure", ["owner", "binding", "clock", "exe"])
def test_current_attempt_denies_before_read(current, monkeypatch, failure):
    monkeypatch.setattr(transport, "_run_exact_transport", lambda **_: pytest.fail("native read"))
    if failure == "owner":
        current["owner_ready"] = lambda: False
    elif failure == "binding":
        monkeypatch.setattr(transport, "_BINDING_PIN", "0" * 64)
    elif failure == "clock":
        monkeypatch.setattr(transport, "_utc_now", lambda: current["window"].last_start)
    elif failure == "exe":
        monkeypatch.setattr(transport, "_PWSH_SIGNED_REPLACEMENT", "f" * 64)
    with pytest.raises(ValueError, match="H20_PHASE_HOST_UNQUALIFIED"):
        transport.run_current_h20_read(**current)
    assert not current["run"].exists()


def test_current_attempt_rechecks_start_cutoff_at_guest_admission(current, monkeypatch):
    def guest(*, admission_ready, **_):
        assert admission_ready() is False
        raise ValueError("late guest was not admitted")

    def slow_configure(**kw):
        monkeypatch.setattr(transport, "_utc_now", lambda: current["window"].last_start)
        return kw["invoke"](admission_ready=lambda: True)

    monkeypatch.setattr(transport, "_invoke_h20_read", guest)
    monkeypatch.setattr(transport, "_run_exact_transport", slow_configure)
    with pytest.raises(ValueError, match="late guest was not admitted"):
        transport.run_current_h20_read(**current)
    assert (current["run"] / "ATTEMPT").is_file()


def test_owner_loss_during_census_withholds_transport(current, monkeypatch):
    still_owned = True
    seen = []

    def census(**_):
        nonlocal still_owned
        seen.append("census")
        still_owned = False
        return True

    class Native:
        def __init__(self, job, env, fresh, deadline):
            self.fresh = fresh

        def invoke(self):
            self.fresh(phase="before_create")
            pytest.fail("continued after losing independent owner proof")

    def configure(*_):
        return SimpleNamespace(namespace=dict(SOURCE={"image": "image"}, JOB=None), fresh=census)

    monkeypatch.setattr(transport, "_native_sources", lambda: (configure, Native, lambda *_: None))
    monkeypatch.setattr(transport, "bind_h20_web_census", lambda *_: None)
    entry = current["entry_file"]
    with pytest.raises(ValueError, match="H20_PHASE_HOST_UNQUALIFIED"):
        transport._run_exact_transport(
            binding=dict(mounts=[], sanitized_environment={}),
            out=current["run"],
            entry_file=entry,
            entry_snapshot=transport._read(entry),
            entry_sha256=current["entry_sha256"],
            guest_sha256=transport._GUEST_PIN,
            image="image",
            deadline=transport._Dec1Deadline(
                opens=current["window"].opens,
                last_start=current["window"].last_start,
                hard_stop=current["window"].hard_stop,
            ),
            invoke=lambda **kw: kw["transport"](),
            owner_ready=lambda: still_owned,
        )
    assert seen == ["census"]
