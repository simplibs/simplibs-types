from typing import Any
from simplibs.types.primitive.int.parametrized.int_le import int_le
from simplibs.validate.testing import assert_type_contract


def test_int_le_contract(subtests: Any) -> None:
    le_hundred = int_le(100)

    assert_type_contract(
        subtests,
        type_=le_hundred,
        valid_values=[
            -10,
            0,
            100,
        ],
        invalid_values=[
            101,    # Fails on LESS_OR_EQUAL
            200,    # Fails on LESS_OR_EQUAL
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "LESS_OR_EQUAL_ERROR",
            "LESS_OR_EQUAL_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
