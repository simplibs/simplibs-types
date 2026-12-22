from typing import Any
from simplibs.types.primitive.str.direct.str_camel_case import str_camel_case
from simplibs.validate.testing import assert_type_contract


def test_str_camel_case_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_camel_case,
        valid_values=[
            "camelCase",
            "a",
            "myVar2",
            "myHTTPServer",
            "x1Y2",
        ],
        invalid_values=[
            "",
            "CamelCase",
            "snake_case",
            "kebab-case",
            "1abc",
            "my var",
            "camelCase\n",
            "myVar٣",  # Non-ASCII digit
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )
