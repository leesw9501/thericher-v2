"""Fixed Jan5 H123-to-score bridge; the owner supplies only admitted input."""

from datetime import UTC, datetime
from types import MappingProxyType

import numpy as np

from thericher_v2.ops.h3_dec4_fixed_half_plan import _make_forward_for_keys
from thericher_v2.research.prospective_h3_forecast import _FIELDS, _vector

ROLE = "FUTURE_20270104_ASOF_20270105"
KEYS = tuple(f"20270105|{i:02d}" for i in range(17))
CONTEXT_CLOSE = datetime(2027, 1, 4, 21, tzinfo=UTC)
DECISION = datetime(2027, 1, 5, 14, 25, tzinfo=UTC)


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
            not isinstance(value, np.ndarray) or value.dtype.hasobject
            for value in arrays.values()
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
