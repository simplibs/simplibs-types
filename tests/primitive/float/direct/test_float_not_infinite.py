from typing import Any
from simplibs.types.primitive.float.direct.float_not_infinite import float_not_infinite
from simplibs.validate.testing import assert_type_contract


def test_float_not_infinite_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=float_not_infinite,
        valid_values=[
            0.0,
            1.5,
            -100.25,
        ],
        invalid_values=[
            float("inf"),   # Fails on NOT_RULE
            float("-inf"),  # Fails on NOT_RULE
            True,           # Fails on IS_INSTANCE (a bool is not a float)
        ],
        expected_error_name=[
            "NOT_RULE_ERROR",
            "NOT_RULE_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )
