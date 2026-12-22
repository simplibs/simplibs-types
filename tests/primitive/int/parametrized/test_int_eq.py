from typing import Any
from simplibs.types.primitive.int.parametrized.int_eq import int_eq
from simplibs.validate.testing import assert_type_contract


def test_int_eq_contract(subtests: Any) -> None:
    must_be_seven = int_eq(7)

    assert_type_contract(
        subtests,
        type_=must_be_seven,
        valid_values=[
            7,
        ],
        invalid_values=[
            0,      # Fails on EQUALS
            6,      # Fails on EQUALS
            8,      # Fails on EQUALS
            -7,     # Fails on EQUALS
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "EQUALS_ERROR",
            "EQUALS_ERROR",
            "EQUALS_ERROR",
            "EQUALS_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
