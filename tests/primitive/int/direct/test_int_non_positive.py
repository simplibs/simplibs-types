from typing import Any
from simplibs.types.primitive.int.direct.int_non_positive import int_non_positive
from simplibs.validate.testing import assert_type_contract


def test_int_non_positive_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_non_positive,
        valid_values=[
            0,
            -1,
            -100,
        ],
        invalid_values=[
            1,      # Fails on LESS_OR_EQUAL
            10,     # Fails on LESS_OR_EQUAL
            100,    # Fails on LESS_OR_EQUAL
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "LESS_OR_EQUAL_ERROR",
            "LESS_OR_EQUAL_ERROR",
            "LESS_OR_EQUAL_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
