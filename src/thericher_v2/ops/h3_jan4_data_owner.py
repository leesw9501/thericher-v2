"""Host attachment for the Jan4 MODP1 input consumed by the Jan5 forecast."""

import re
from collections.abc import Callable
from dataclasses import asdict, dataclass
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from types import ModuleType

from thericher_v2.data.kis_paper_h3_capture import _is_utc, _read_native
from thericher_v2.data.kis_paper_h3_producer import (
    JAN4_CAPTURE_CLOSES_UTC,
    JAN4_CAPTURE_OPENS_UTC,
    JAN4_INPUT_HARD_STOP_UTC,
    produce_jan4_h3_publisher_input_once,
)
from thericher_v2.execution.kis_market_data import KisPaperMarketDataConfig
from thericher_v2.execution.kis_paper_data_capture import CaptureReadiness
from thericher_v2.research.prospective_h3_forecast import _json

RUN = "h3-jan4-modp1-owner-20270104-v1"
_H123_CONTRACT_SHA256 = "075e9c5ddf495ef9e59d83d08f298ab840e0507b8a92d626387a902d33da003e"


@dataclass(frozen=True)
class Jan4DataEvidence:
    source_run: str
    data_source_sha256: str
    session_basis_sha256: str
    data_owner_sha256: str
    parser_sha256: str


@dataclass(frozen=True)
class Jan4DataPins:
    market_root: Path
    artifact_root: Path
    input_root: Path
    evidence: Jan4DataEvidence
    synthetic: bool = False


@dataclass(frozen=True)
class Jan4DataResult:
    """Native READY plus its host binding, not a successful external owner exit."""

    pins: Jan4DataPins
    ready_sha256: str

    @property
    def result_sha256(self) -> str:
        return sha256(
            _json(
                dict(
                    schema="H3_JAN4_DATA_RESULT_V1",
                    evidence=asdict(self.pins.evidence),
                    market_root=str(self.pins.market_root),
                    artifact_root=str(self.pins.artifact_root),
                    input_root=str(self.pins.input_root),
                    synthetic=self.pins.synthetic,
                    ready_sha256=self.ready_sha256,
                )
            )
        ).hexdigest()


def _bound_h123_contract(pin, source):
    if (
        pin != _H123_CONTRACT_SHA256
        or type(source) is not bytes
        or sha256(source).hexdigest() != pin
    ):
        raise ValueError("jan4_h123_parser_pin")
    module = ModuleType("jan4_pinned_h123_contract")
    exec(compile(source, "<pinned H123 contract>", "exec", dont_inherit=True), vars(module))
    return module


def run_jan4_data_owner(
    pins: Jan4DataPins,
    *,
    clock: Callable[[], datetime],
    probe: Callable[[Jan4DataPins], Jan4DataEvidence | None],
    config_loader: Callable[[], KisPaperMarketDataConfig],
    prefix_features: Callable,
    parse_input: Callable | None = None,
    parser_source: bytes | None = None,
    monotonic: Callable[[], float] | None = None,
    sleeper: Callable[[float], None] | None = None,
) -> Jan4DataResult:
    """Use one already-claimed host attempt with the native dated producer.

    The launcher authenticates the fresh Jan4 source tree before importing it,
    binds the actual transform/parser and scoped loader, and holds exclusive
    ownership of the attempt and roots. The probe returns independently checked
    evidence (never echoes the pins): the current dated source, the trusted
    regular-session MODP1 basis and finality, and the persisted attempt digest
    joined to the actual process, exclusive collector scope, roots and mode.
    It withholds on unknown evidence. A result cannot substitute for external
    owner closure. No closure is written and no interrupted run is retried.
    """
    if (
        type(pins) is not Jan4DataPins
        or type(pins.synthetic) is not bool
        or type(pins.evidence) is not Jan4DataEvidence
        or pins.evidence.source_run != RUN
        or not all(
            type(pin) is str and re.fullmatch(r"[0-9a-f]{64}", pin)
            for pin in (
                pins.evidence.data_source_sha256,
                pins.evidence.session_basis_sha256,
                pins.evidence.data_owner_sha256,
                pins.evidence.parser_sha256,
            )
        )
        or not all(map(callable, (clock, probe, config_loader, prefix_features)))
        or (pins.synthetic and (not callable(parse_input) or parser_source is not None))
        or (not pins.synthetic and (parse_input is not None or type(parser_source) is not bytes))
    ):
        raise ValueError("jan4_data_pins")
    last = JAN4_CAPTURE_OPENS_UTC

    def checked_clock(cutoff=JAN4_INPUT_HARD_STOP_UTC):
        nonlocal last
        now = clock()
        if not _is_utc(now) or not last <= now < cutoff:
            raise ValueError("jan4_data_clock")
        last = now
        return now

    def admit(cutoff):
        checked_clock(cutoff)
        observed = probe(pins)
        if type(observed) is not Jan4DataEvidence or observed != pins.evidence:
            raise ValueError("jan4_data_evidence")
        checked_clock(cutoff)

    def owner_ready():
        admit(JAN4_CAPTURE_CLOSES_UTC)
        return CaptureReadiness(True)

    def settings():
        admit(JAN4_CAPTURE_CLOSES_UTC)
        return config_loader()

    def parse(root, **binding):
        admit(JAN4_INPUT_HARD_STOP_UTC)
        parsed = parse_input(root, **binding)
        admit(JAN4_INPUT_HARD_STOP_UTC)
        return parsed

    admit(JAN4_CAPTURE_CLOSES_UTC)
    if not pins.synthetic:
        parse_input = _bound_h123_contract(pins.evidence.parser_sha256, parser_source).parse_input
    produced = produce_jan4_h3_publisher_input_once(
        market_root=pins.market_root,
        artifact_root=pins.artifact_root,
        input_root=pins.input_root,
        data_source_sha256=pins.evidence.data_source_sha256,
        synthetic=pins.synthetic,
        clock=checked_clock,
        owner_ready=owner_ready,
        config_loader=settings,
        prefix_features=prefix_features,
        parse_input=parse,
        monotonic=monotonic,
        sleeper=sleeper,
    )
    admit(JAN4_INPUT_HARD_STOP_UTC)
    ready = _read_native(pins.input_root, str(pins.input_root / "READY.json"))
    if sha256(ready).hexdigest() != produced.ready_sha256:
        raise ValueError("jan4_data_ready_changed")
    checked_clock()
    return Jan4DataResult(pins, produced.ready_sha256)
