from typing import Any
from simplibs.types.primitive.int.parametrized.int_ne import int_ne
from simplibs.validate.testing import assert_type_contract


def test_int_ne_contract(subtests: Any) -> None:
    not_thirteen = int_ne(13)

    assert_type_contract(
        subtests,
        type_=not_thirteen,
        valid_values=[
            0,
            12,
            14,
            -13,
        ],
        invalid_values=[
            13,     # Forbidden value
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "NOT_EQUALS_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
