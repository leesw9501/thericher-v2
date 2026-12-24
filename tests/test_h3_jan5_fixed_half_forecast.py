import numpy as np
import pytest

from test_nov30_h3_checkpoint_loader import SCALE, arrays, synthetic  # noqa: F401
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
