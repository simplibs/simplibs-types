from typing import Any
from simplibs.types.primitive.str.direct.str_digit import str_digit
from simplibs.validate.testing import assert_type_contract


def test_str_digit_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_digit,
        valid_values=[
            "0",
            "1234567890",
        ],
        invalid_values=[
            "",
            "123a",
            "-123",
            "12.3",
        ],
        expected_error_name="IS_DIGIT_STRING_ERROR",
        verbose=False,
    )
