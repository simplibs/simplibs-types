from typing import Any
from simplibs.types.primitive.str.direct.str_hex import str_hex
from simplibs.validate.testing import assert_type_contract


def test_str_hex_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_hex,
        valid_values=[
            "0",
            "ff",
            "DEADBEEF",
            "0123456789abcdefABCDEF",
        ],
        invalid_values=[
            "",
            "0x1f",
            "#fff",
            "xyz",
            "ff ff",
            "ff\n",
            "٣f",  # Non-ASCII digit
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )
