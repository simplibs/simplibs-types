from typing import Any
from simplibs.types.primitive.int.parametrized.int_lt import int_lt
from simplibs.validate.testing import assert_type_contract


def test_int_lt_contract(subtests: Any) -> None:
    lt_hundred = int_lt(100)

    assert_type_contract(
        subtests,
        type_=lt_hundred,
        valid_values=[
            -10,
            0,
            99,
        ],
        invalid_values=[
            100,    # Fails: strictly less than 100 required
            101,    # Fails on LESS_THAN
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "LESS_THAN_ERROR",
            "LESS_THAN_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
