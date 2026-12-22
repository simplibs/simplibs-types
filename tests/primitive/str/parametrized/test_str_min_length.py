from typing import Any
from simplibs.types.primitive.str.parametrized.str_min_length import str_min_length
from simplibs.validate.testing import assert_type_contract


def test_str_min_length_contract(subtests: Any) -> None:
    non_trivial_str = str_min_length(3)

    assert_type_contract(
        subtests,
        type_=non_trivial_str,
        valid_values=[
            "abc",
            "abcd",
        ],
        invalid_values=[
            "",
            "ab",
        ],
        expected_error_name="HAS_LENGTH_ERROR",
        verbose=False,
    )
