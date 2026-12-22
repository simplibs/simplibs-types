from typing import Any
from simplibs.types.primitive.str.direct.str_no_whitespace import str_no_whitespace
from simplibs.validate.testing import assert_type_contract


def test_str_no_whitespace_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_no_whitespace,
        valid_values=[
            "",
            "hello",
            "123-abc_xyz",
        ],
        invalid_values=[
            "word\n",  # Trailing newline
            "hello world",
            " ",
            "hello\nworld",
            "\ttest",
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )
