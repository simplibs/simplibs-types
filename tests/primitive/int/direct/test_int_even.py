from typing import Any
from simplibs.types.primitive.int.direct.int_even import int_even
from simplibs.validate.testing import assert_type_contract


def test_int_even_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_even,
        valid_values=[
            0,
            2,
            -2,
            100,
            -100,
        ],
        invalid_values=[
            1,      # Fails on IS_EVEN
            -1,     # Fails on IS_EVEN
            3,      # Fails on IS_EVEN
            99,     # Fails on IS_EVEN
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "IS_EVEN_ERROR",
            "IS_EVEN_ERROR",
            "IS_EVEN_ERROR",
            "IS_EVEN_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
