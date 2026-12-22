from typing import Any
from simplibs.types.primitive.int_float.direct.int_float_zero import int_float_zero
from simplibs.validate.testing import assert_type_contract


def test_int_float_zero_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_float_zero,
        valid_values=[
            0,
            0.0,
            -0.0,
        ],
        invalid_values=[
            1,         # Fails on IS_ZERO
            -1,        # Fails on IS_ZERO
            0.00001,   # Fails on IS_ZERO
            -0.00001,  # Fails on IS_ZERO
            True,      # Fails on IS_PRIMITIVE_NUMBER (a bool is not a number)
            False,     # Fails on IS_PRIMITIVE_NUMBER
        ],
        expected_error_name=[
            "IS_ZERO_ERROR",
            "IS_ZERO_ERROR",
            "IS_ZERO_ERROR",
            "IS_ZERO_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
        ],
        verbose=False,
    )
