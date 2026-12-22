from typing import Any
from simplibs.types.primitive.int.direct.int_non_negative import int_non_negative
from simplibs.validate.testing import assert_type_contract


def test_int_non_negative_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_non_negative,
        valid_values=[
            0,
            1,
            100,
        ],
        invalid_values=[
            -1,     # Fails on GREATER_OR_EQUAL
            -10,    # Fails on GREATER_OR_EQUAL
            -100,   # Fails on GREATER_OR_EQUAL
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "GREATER_OR_EQUAL_ERROR",
            "GREATER_OR_EQUAL_ERROR",
            "GREATER_OR_EQUAL_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
