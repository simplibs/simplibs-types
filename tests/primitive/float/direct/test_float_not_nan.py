from typing import Any
from simplibs.types.primitive.float.direct.float_not_nan import float_not_nan
from simplibs.validate.testing import assert_type_contract


def test_float_not_nan_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=float_not_nan,
        valid_values=[
            0.0,
            1.5,
            float("inf"),
            float("-inf"),
        ],
        invalid_values=[
            float("nan"),  # Fails on NOT_RULE
            True,          # Fails on IS_INSTANCE (a bool is not a float)
        ],
        expected_error_name=[
            "NOT_RULE_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )
