from typing import Any
from simplibs.types.primitive.str.direct.str_snake_case import str_snake_case
from simplibs.validate.testing import assert_type_contract


def test_str_snake_case_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_snake_case,
        valid_values=[
            "my_variable_name",
            "var",
            "variable_123",
        ],
        invalid_values=[
            "my_var\n",  # Trailing newline
            "",
            "123_variable",
            "_my_variable",
            "my_variable_",
            "my__variable",
            "MyVariable",
            "my-variable",
            "my_var_٣",  # Non-ASCII digit
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )
