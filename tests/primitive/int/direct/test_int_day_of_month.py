from typing import Any
from simplibs.types.primitive.int.direct.int_day_of_month import int_day_of_month
from simplibs.validate.testing import assert_type_contract


def test_int_day_of_month_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_day_of_month,
        valid_values=[
            1,
            15,
            31,
        ],
        invalid_values=[
            0,      # Fails on IN_RANGE
            32,     # Fails on IN_RANGE
            -1,     # Fails on IN_RANGE
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
