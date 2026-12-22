from typing import Any
from simplibs.types.primitive.str.direct.str_email import str_email
from simplibs.validate.testing import assert_type_contract


def test_str_email_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_email,
        valid_values=[
            "user@example.com",
            "john.doe@sub.domain.org",
            "a@b.cz",
        ],
        invalid_values=[
            "a@b.cz\n",  # Trailing newline
            "",
            "invalid.email",
            "@domain.com",
            "user@",
            "user@domain",
            "user name@domain.com",
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )
