from typing import Any
from simplibs.types.primitive.int.direct.int_zero import int_zero
from simplibs.validate.testing import assert_type_contract


def test_int_zero_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_zero,
        valid_values=[
            0,
        ],
        invalid_values=[
            1,      # Fails on IS_ZERO
            -1,     # Fails on IS_ZERO
            100,    # Fails on IS_ZERO
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "IS_ZERO_ERROR",
            "IS_ZERO_ERROR",
            "IS_ZERO_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
