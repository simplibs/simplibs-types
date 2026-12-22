from typing import Any
from simplibs.types.primitive.int.direct.int_uint8 import int_uint8
from simplibs.validate.testing import assert_type_contract


def test_int_uint8_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_uint8,
        valid_values=[
            0,
            128,
            255,
        ],
        invalid_values=[
            -1,     # Fails on IN_RANGE
            256,    # Fails on IN_RANGE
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
