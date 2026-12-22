from typing import Any
from simplibs.types.primitive.str.direct.str_ascii import str_ascii
from simplibs.validate.testing import assert_type_contract


def test_str_ascii_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_ascii,
        valid_values=[
            "",
            "Hello World",
            "123!@#",
        ],
        invalid_values=[
            "Příliš žluťoučký kůň",
            "emoji 😀",
        ],
        expected_error_name="IS_ASCII_ERROR",
        verbose=False,
    )
