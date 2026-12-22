from typing import Any
from simplibs.types.primitive.float.direct.float_not_zero import float_not_zero
from simplibs.validate.testing import assert_type_contract


def test_float_not_zero_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=float_not_zero,
        valid_values=[
            1.0,
            -1.0,
            100.5,
            -100.5,
        ],
        invalid_values=[
            0.0,   # Fails on NOT_RULE
            -0.0,  # Fails on NOT_RULE
            True,  # Fails on IS_INSTANCE (a bool is not a float)
        ],
        expected_error_name=[
            "NOT_RULE_ERROR",
            "NOT_RULE_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )
