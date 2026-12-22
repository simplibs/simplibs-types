from typing import Any
from simplibs.types.primitive.str.parametrized.str_length import str_length
from simplibs.validate.testing import assert_type_contract


def test_str_length_contract(subtests: Any) -> None:
    four_chars = str_length(4)

    assert_type_contract(
        subtests,
        type_=four_chars,
        valid_values=[
            "abcd",
            "1234",
        ],
        invalid_values=[
            "",
            "abc",
            "abcde",
        ],
        expected_error_name="HAS_LENGTH_ERROR",
        verbose=False,
    )
