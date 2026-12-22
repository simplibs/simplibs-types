from typing import Any
from simplibs.types.primitive.int_float.direct.int_float_negative import int_float_negative
from simplibs.validate.testing import assert_type_contract


def test_int_float_negative_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_float_negative,
        valid_values=[
            -1,
            -100,
            -0.00001,
            -1.5,
        ],
        invalid_values=[
            0,      # Fails on LESS_THAN
            0.0,    # Fails on LESS_THAN
            1,      # Fails on LESS_THAN
            1.5,    # Fails on LESS_THAN
            True,   # Fails on IS_PRIMITIVE_NUMBER (a bool is not a number)
            False,  # Fails on IS_PRIMITIVE_NUMBER
        ],
        expected_error_name=[
            "LESS_THAN_ERROR",
            "LESS_THAN_ERROR",
            "LESS_THAN_ERROR",
            "LESS_THAN_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
        ],
        verbose=False,
    )
