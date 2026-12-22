from typing import Any
from simplibs.types.primitive.int.direct.int_negative import int_negative
from simplibs.validate.testing import assert_type_contract


def test_int_negative_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_negative,
        valid_values=[
            -1,
            -10,
            -1000,
        ],
        invalid_values=[
            0,      # Fails on LESS_THAN
            1,      # Fails on LESS_THAN
            100,    # Fails on LESS_THAN
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "LESS_THAN_ERROR",
            "LESS_THAN_ERROR",
            "LESS_THAN_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
