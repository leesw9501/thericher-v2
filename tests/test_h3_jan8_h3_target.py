import json
import os
from dataclasses import replace
from datetime import date, timedelta
from decimal import Decimal
from types import SimpleNamespace

import pytest

from thericher_v2.data.kis_paper_h3_capture import H3DailyCapture
from thericher_v2.data.kis_paper_h3_daily_panel import qualify_h3_daily_panel
from thericher_v2.execution.kis_paper_data_capture import CaptureResult
from thericher_v2.ops import h3_jan8_h3_target as target

_TICK = timedelta(microseconds=1)


@pytest.fixture
def invented(tmp_path, monkeypatch):
    data, market = tmp_path / "data", tmp_path / "market"
    source = data / "source/SOURCE.json"
    source.parent.mkdir(parents=True)
    source.write_bytes(b'{"invented":true}')
    pins = target.Jan8TargetPins(
        owner="invented-jan8-owner",
        source_sha256=target._sha(source.read_bytes()),
        attempt_sha256="a" * 64,
        session_basis_sha256="b" * 64,
        data_root=data,
        market_root=market,
        prebound_at=target.ENTRY_OPEN - timedelta(days=2),
        seal_before=target.RELEASE_AT + timedelta(minutes=1),
    )
    box = SimpleNamespace(
        now=target.CAPTURE_OPENS, calls=0, capture_closed_at=None, returned_at=None
    )
    birth = f"win-filetime:{target.proof._ticks(box.now)}"
    pid = os.getpid()
    monkeypatch.setattr(
        target, "process_start", lambda candidate: birth if candidate == pid else None
    )
    calls = []

    def create(role, path):
        calls.append(role)
        path.mkdir()
        return True

    def native_capture(plan, create_child, verify_roots):
        box.calls += 1
        assert plan.as_of == date(2027, 1, 8)
        capture = data / "run/capture"
        assert create_child(market) and create_child(capture)
        verify_roots()
        completed, native = {}, []
        for i, query in enumerate(plan.queries, 1):
            raw = target._json(
                [
                    dict(
                        xymd=day.strftime("%Y%m%d"),
                        open=str(100 + i + j),
                        high="1000",
                        low="1",
                        clos=str(101 + i + j),
                        tvol="1",
                    )
                    for j, day in reversed(tuple(enumerate(plan.sessions)))
                ]
            )
            page = market / f"GET-{i:06d}.native.json"
            page.write_bytes(raw)
            ref = {"path": str(page), "sha256": target._sha(raw)}
            result = CaptureResult(query.key, "ACCEPTED", row_count=60, native=ref)
            native.append((result, raw))
            completed[query.key] = dict(
                query_key=query.key,
                status="ACCEPTED",
                cache_hit=False,
                reason=None,
                row_count=60,
                native=ref,
            )
        state = target._json(
            dict(
                version="kis-paper-data-capture-v1",
                contract=dict(
                    market_root=str(market),
                    artifact_root=str(capture),
                    queries=[query.document() for query in plan.queries],
                ),
                GET=19,
                POST=1,
                retry=0,
                pending=None,
                failed_attempts=[],
                started_utc=box.now.isoformat(),
                completed=completed,
            )
        )
        (capture / "capture-state.json").write_bytes(state)
        closed = box.capture_closed_at or target.CAPTURE_CLOSES - _TICK
        box.now = box.returned_at or closed
        return H3DailyCapture(qualify_h3_daily_panel(plan, native), target._sha(state), closed)

    def write():
        return target.write_jan8_h3_capture(
            pins,
            prebind_sha256=pins.prebind_sha256,
            capture_once=native_capture,
            create_root=create,
            owner_ready=lambda: True,
            clock=lambda: box.now,
        )

    def read(digest, **overrides):
        options = (
            dict(
                prebind_sha256=pins.prebind_sha256,
                data_owner_sha256=digest,
                data_owner_closed=lambda candidate, stamp, sha: (
                    (candidate, stamp, sha) == (pid, birth, digest)
                ),
                reader_ready=lambda: True,
                clock=lambda: box.now,
            )
            | overrides
        )
        return target.read_jan8_h3_target(pins, **options)

    return box, pins, calls, write, read


def test_native_page_custody_round_trip(invented, monkeypatch):
    box, pins, calls, write, read = invented
    bounded_read = target.proof._bounded_read
    paths = []

    def observe(path, *args):
        paths.append(path)
        return bounded_read(path, *args)

    monkeypatch.setattr(target.proof, "_bounded_read", observe)
    digest = write()
    assert calls == ["run", "market", "capture"] and box.calls == 1
    assert all(path.parent != pins.market_root for path in paths)
    paths.clear()
    with pytest.raises(ValueError, match="read_denied"):
        read(digest)
    assert paths == []

    box.now = target.RELEASE_AT
    with pytest.raises(ValueError, match="owner_not_closed"):
        read(digest, data_owner_closed=lambda *_: 1)
    assert [path.name for path in paths] == ["SOURCE.json", "OWNER-CLOSED.json", "ATTEMPT.json"]
    paths.clear()
    marks = read(digest)
    assert marks.sessions == tuple(date(2027, 1, day) for day in (5, 6, 7, 8))
    assert len(marks.opens) == 4 and len(marks.closes) == 3
    assert len(marks.symbols) == 17 and marks.opens[0][0] == Decimal(157)
    pages = [pins.market_root / f"GET-{i:06d}.native.json" for i in range(1, 20)]
    assert [path for path in paths if path.parent == pins.market_root] == pages * 2
    assert {path.name for path in paths if path.parent != pins.market_root} == {
        "SOURCE.json",
        "OWNER-CLOSED.json",
        "ATTEMPT.json",
        "TARGET-PIN.json",
        "TARGET-CUSTODY.json",
        "capture-state.json",
    }
    pages[0].write_bytes(pages[0].read_bytes() + b" ")
    with pytest.raises(ValueError, match="member_digest"):
        read(digest)


def test_capture_close_is_exclusive_and_attempt_cannot_restart(invented):
    box, pins, _, write, _ = invented
    box.capture_closed_at = target.CAPTURE_CLOSES
    with pytest.raises(ValueError, match="capture_result"):
        write()
    assert not (pins.data_root / "run/OWNER-CLOSED.json").exists()
    box.now = target.CAPTURE_OPENS
    with pytest.raises(ValueError, match="fresh_scope"):
        write()
    assert box.calls == 1


def test_publication_deadline_is_exclusive(invented):
    box, pins, _, write, _ = invented
    box.returned_at = pins.seal_before
    with pytest.raises(ValueError, match="capture_clock"):
        write()
    assert not (pins.data_root / "run/OWNER-CLOSED.json").exists()


def test_session_basis_is_bound_at_precommit_and_in_seal(invented, monkeypatch):
    box, pins, _, write, read = invented
    other = "c" * 64
    assert replace(pins, session_basis_sha256=other).prebind_sha256 != pins.prebind_sha256
    with pytest.raises(ValueError, match="session_basis"):
        _ = replace(pins, session_basis_sha256="unknown").prebind_sha256

    write()
    run = pins.data_root / "run"
    seal_path = run / "target/TARGET-CUSTODY.json"
    seal = json.loads(seal_path.read_bytes())
    assert seal["session_basis_sha256"] == pins.session_basis_sha256
    seal_raw = target._json(seal | {"session_basis_sha256": other})
    seal_path.write_bytes(seal_raw)
    closure_path = run / "OWNER-CLOSED.json"
    closure = json.loads(closure_path.read_bytes())
    closure_raw = target._json(closure | {"target_custody_sha256": target._sha(seal_raw)})
    closure_path.write_bytes(closure_raw)
    box.now = target.RELEASE_AT
    bounded_read = target.proof._bounded_read

    def forbid_pages(path, *args):
        assert path.parent != pins.market_root
        return bounded_read(path, *args)

    monkeypatch.setattr(target.proof, "_bounded_read", forbid_pages)
    with pytest.raises(ValueError, match="target_custody"):
        read(target._sha(closure_raw))


@pytest.mark.parametrize("change", ["release_at", "prebound_at", "seal_before"])
def test_prebind_rejects_wrong_cohort_clock(invented, change):
    _, pins, _, _, _ = invented
    invalid = dict(
        release_at=target.RELEASE_AT - _TICK,
        prebound_at=target.ENTRY_OPEN,
        seal_before=target.PUBLICATION_HARD_STOP + _TICK,
    )
    with pytest.raises(ValueError, match="pin_clock"):
        _ = replace(pins, **{change: invalid[change]}).prebind_sha256
