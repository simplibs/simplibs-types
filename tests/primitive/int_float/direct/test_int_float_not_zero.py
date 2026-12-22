from typing import Any
from simplibs.types.primitive.int_float.direct.int_float_not_zero import int_float_not_zero
from simplibs.validate.testing import assert_type_contract


def test_int_float_not_zero_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_float_not_zero,
        valid_values=[
            1,
            -1,
            0.00001,
            -123.45,
        ],
        invalid_values=[
            0,      # Fails on NOT_RULE
            0.0,    # Fails on NOT_RULE
            -0.0,   # Fails on NOT_RULE
            True,   # Fails on IS_PRIMITIVE_NUMBER (a bool is not a number)
            False,  # Fails on IS_PRIMITIVE_NUMBER
        ],
        expected_error_name=[
            "NOT_RULE_ERROR",
            "NOT_RULE_ERROR",
            "NOT_RULE_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
        ],
        verbose=False,
    )
