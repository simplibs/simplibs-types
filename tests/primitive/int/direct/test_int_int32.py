from typing import Any
from simplibs.types.primitive.int.direct.int_int32 import int_int32
from simplibs.validate.testing import assert_type_contract


def test_int_int32_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_int32,
        valid_values=[
            -2147483648,
            0,
            2147483647,
        ],
        invalid_values=[
            -2147483649,  # Fails on IN_RANGE
            2147483648,   # Fails on IN_RANGE
            True,         # Fails on IS_INTEGER (a bool is not a number)
            False,        # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
