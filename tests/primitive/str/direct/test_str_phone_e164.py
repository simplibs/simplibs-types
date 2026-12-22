from typing import Any
from simplibs.types.primitive.str.direct.str_phone_e164 import str_phone_e164
from simplibs.validate.testing import assert_type_contract


def test_str_phone_e164_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_phone_e164,
        valid_values=[
            "+420123456789",
            "+14155552671",
            "+12",
            "+123456789012345",
        ],
        invalid_values=[
            "",
            "420123456789",
            "+0123456",
            "+1",
            "+1234567890123456",
            "+420 123 456 789",
            "+42a123",
            "+420123456789\n",
            "+٤٢٠123456789",  # Non-ASCII digit
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )
