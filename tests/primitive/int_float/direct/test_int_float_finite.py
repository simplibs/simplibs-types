from typing import Any
from simplibs.types.primitive.int_float.direct.int_float_finite import int_float_finite
from simplibs.validate.testing import assert_type_contract


def test_int_float_finite_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_float_finite,
        valid_values=[
            0,
            42,
            -100,
            0.0,
            3.14159,
            -123.45,
        ],
        invalid_values=[
            float("nan"),   # Fails on IS_FINITE
            float("inf"),   # Fails on IS_FINITE
            float("-inf"),  # Fails on IS_FINITE
            True,           # Fails on IS_PRIMITIVE_NUMBER (a bool is not a number)
            False,          # Fails on IS_PRIMITIVE_NUMBER
        ],
        expected_error_name=[
            "IS_FINITE_ERROR",
            "IS_FINITE_ERROR",
            "IS_FINITE_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
        ],
        verbose=False,
    )
