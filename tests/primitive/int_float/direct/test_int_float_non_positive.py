from typing import Any
from simplibs.types.primitive.int_float.direct.int_float_non_positive import int_float_non_positive
from simplibs.validate.testing import assert_type_contract


def test_int_float_non_positive_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_float_non_positive,
        valid_values=[
            0,
            -10,
            0.0,
            -42.5,
        ],
        invalid_values=[
            1,        # Fails on LESS_OR_EQUAL
            10,       # Fails on LESS_OR_EQUAL
            0.00001,  # Fails on LESS_OR_EQUAL
            42.5,     # Fails on LESS_OR_EQUAL
            True,     # Fails on IS_PRIMITIVE_NUMBER (a bool is not a number)
            False,    # Fails on IS_PRIMITIVE_NUMBER
        ],
        expected_error_name=[
            "LESS_OR_EQUAL_ERROR",
            "LESS_OR_EQUAL_ERROR",
            "LESS_OR_EQUAL_ERROR",
            "LESS_OR_EQUAL_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
        ],
        verbose=False,
    )
