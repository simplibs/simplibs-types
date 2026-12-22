from typing import Any
from simplibs.types.primitive.int.direct.int_int16 import int_int16
from simplibs.validate.testing import assert_type_contract


def test_int_int16_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_int16,
        valid_values=[
            -32768,
            0,
            32767,
        ],
        invalid_values=[
            -32769,  # Fails on IN_RANGE
            32768,   # Fails on IN_RANGE
            True,    # Fails on IS_INTEGER (a bool is not a number)
            False,   # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
