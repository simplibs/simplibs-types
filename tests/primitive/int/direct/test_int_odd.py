from typing import Any
from simplibs.types.primitive.int.direct.int_odd import int_odd
from simplibs.validate.testing import assert_type_contract


def test_int_odd_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_odd,
        valid_values=[
            1,
            -1,
            3,
            -3,
            99,
        ],
        invalid_values=[
            0,      # Fails on IS_ODD
            2,      # Fails on IS_ODD
            -2,     # Fails on IS_ODD
            100,    # Fails on IS_ODD
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "IS_ODD_ERROR",
            "IS_ODD_ERROR",
            "IS_ODD_ERROR",
            "IS_ODD_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
