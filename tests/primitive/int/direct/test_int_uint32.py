from typing import Any
from simplibs.types.primitive.int.direct.int_uint32 import int_uint32
from simplibs.validate.testing import assert_type_contract


def test_int_uint32_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_uint32,
        valid_values=[
            0,
            1,
            4294967295,
        ],
        invalid_values=[
            -1,          # Fails on IN_RANGE
            4294967296,  # Fails on IN_RANGE
            True,        # Fails on IS_INTEGER (a bool is not a number)
            False,       # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
