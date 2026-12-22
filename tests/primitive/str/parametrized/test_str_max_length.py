from typing import Any
from simplibs.types.primitive.str.parametrized.str_max_length import str_max_length
from simplibs.validate.testing import assert_type_contract


def test_str_max_length_contract(subtests: Any) -> None:
    short_str = str_max_length(3)

    assert_type_contract(
        subtests,
        type_=short_str,
        valid_values=[
            "",
            "a",
            "abc",
        ],
        invalid_values=[
            "abcd",
        ],
        expected_error_name="HAS_LENGTH_ERROR",
        verbose=False,
    )
