from typing import Any
from simplibs.types.primitive.int.direct.int_minute import int_minute
from simplibs.validate.testing import assert_type_contract


def test_int_minute_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_minute,
        valid_values=[
            0,
            30,
            59,
        ],
        invalid_values=[
            -1,     # Fails on IN_RANGE
            60,     # Fails on IN_RANGE
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
