from typing import Any
from simplibs.types.primitive.int.direct.int_non_negative_even import int_non_negative_even
from simplibs.validate.testing import assert_type_contract


def test_int_non_negative_even_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_non_negative_even,
        valid_values=[
            0,
            2,
            100,
        ],
        invalid_values=[
            -2,     # Fails on GREATER_OR_EQUAL
            1,      # Fails on IS_EVEN
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "GREATER_OR_EQUAL_ERROR",
            "IS_EVEN_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
