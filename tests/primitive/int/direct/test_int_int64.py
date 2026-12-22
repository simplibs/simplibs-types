from typing import Any
from simplibs.types.primitive.int.direct.int_int64 import int_int64
from simplibs.validate.testing import assert_type_contract


def test_int_int64_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_int64,
        valid_values=[
            -9223372036854775808,
            0,
            9223372036854775807,
        ],
        invalid_values=[
            -9223372036854775809,  # Fails on IN_RANGE
            9223372036854775808,   # Fails on IN_RANGE
            True,                  # Fails on IS_INTEGER (a bool is not a number)
            False,                 # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
