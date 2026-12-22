from typing import Any
from simplibs.types.primitive.int.direct.int_hour import int_hour
from simplibs.validate.testing import assert_type_contract


def test_int_hour_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_hour,
        valid_values=[
            0,
            12,
            23,
        ],
        invalid_values=[
            -1,     # Fails on IN_RANGE
            24,     # Fails on IN_RANGE
            100,    # Fails on IN_RANGE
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
