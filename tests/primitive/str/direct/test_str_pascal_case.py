from typing import Any
from simplibs.types.primitive.str.direct.str_pascal_case import str_pascal_case
from simplibs.validate.testing import assert_type_contract


def test_str_pascal_case_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_pascal_case,
        valid_values=[
            "PascalCase",
            "A",
            "MyVar2",
            "HTTPServer",
        ],
        invalid_values=[
            "",
            "pascalCase",
            "Pascal_Case",
            "Pascal-Case",
            "1Abc",
            "Pascal Case",
            "PascalCase\n",
            "MyVar٣",  # Non-ASCII digit
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )
