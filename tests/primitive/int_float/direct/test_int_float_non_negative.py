from typing import Any
from simplibs.types.primitive.int_float.direct.int_float_non_negative import int_float_non_negative
from simplibs.validate.testing import assert_type_contract


def test_int_float_non_negative_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_float_non_negative,
        valid_values=[
            0,
            10,
            0.0,
            42.5,
        ],
        invalid_values=[
            -1,        # Fails on GREATER_OR_EQUAL
            -10,       # Fails on GREATER_OR_EQUAL
            -0.00001,  # Fails on GREATER_OR_EQUAL
            -42.5,     # Fails on GREATER_OR_EQUAL
            True,      # Fails on IS_PRIMITIVE_NUMBER (a bool is not a number)
            False,     # Fails on IS_PRIMITIVE_NUMBER
        ],
        expected_error_name=[
            "GREATER_OR_EQUAL_ERROR",
            "GREATER_OR_EQUAL_ERROR",
            "GREATER_OR_EQUAL_ERROR",
            "GREATER_OR_EQUAL_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
        ],
        verbose=False,
    )
