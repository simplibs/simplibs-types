from typing import Any
from simplibs.types.primitive.str.direct.str_hex_color import str_hex_color
from simplibs.validate.testing import assert_type_contract


def test_str_hex_color_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_hex_color,
        valid_values=[
            "#ffffff",
            "#000000",
            "#FF0000",
            "#1a2b3c",
        ],
        invalid_values=[
            "#ffffff\n",  # Trailing newline
            "ffffff",
            "#fff",
            "#fffffff",
            "#12345g",
            "#٣33333",  # Non-ASCII digit
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )
