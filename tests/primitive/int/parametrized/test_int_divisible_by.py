from typing import Any
from simplibs.types.primitive.int.parametrized.int_divisible_by import int_divisible_by
from simplibs.validate.testing import assert_type_contract


def test_int_divisible_by_contract(subtests: Any) -> None:
    divisible_by_five = int_divisible_by(5)

    assert_type_contract(
        subtests,
        type_=divisible_by_five,
        valid_values=[
            0,
            5,
            10,
            -15,
        ],
        invalid_values=[
            1,      # Fails on DIVISIBLE_BY
            2,      # Fails on DIVISIBLE_BY
            -3,     # Fails on DIVISIBLE_BY
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "DIVISIBLE_BY_ERROR",
            "DIVISIBLE_BY_ERROR",
            "DIVISIBLE_BY_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
