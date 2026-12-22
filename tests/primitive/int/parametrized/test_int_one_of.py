from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.types.primitive.int.parametrized.int_one_of import int_one_of
from simplibs.validate.testing import assert_type_contract


def test_int_one_of_contract(subtests: Any) -> None:
    level = int_one_of(1, 2, 3)

    assert_type_contract(
        subtests,
        type_=level,
        valid_values=[
            1,
            2,
            3,
        ],
        invalid_values=[
            0,      # Fails on IS_IN
            4,      # Fails on IS_IN
            -1,     # Fails on IS_IN
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "IS_IN_ERROR",
            "IS_IN_ERROR",
            "IS_IN_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )


def test_int_one_of_requires_at_least_one_option() -> None:
    with pytest.raises(ParamError):
        int_one_of()
