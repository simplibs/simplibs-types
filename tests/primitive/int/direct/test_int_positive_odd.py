from typing import Any
from simplibs.types.primitive.int.direct.int_positive_odd import int_positive_odd
from simplibs.validate.testing import assert_type_contract


def test_int_positive_odd_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_positive_odd,
        valid_values=[
            1,
            3,
            99,
        ],
        invalid_values=[
            0,      # Fails on GREATER_THAN
            -1,     # Fails on GREATER_THAN
            2,      # Fails on IS_ODD
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "GREATER_THAN_ERROR",
            "GREATER_THAN_ERROR",
            "IS_ODD_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
