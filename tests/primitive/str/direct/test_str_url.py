from typing import Any
from simplibs.types.primitive.str.direct.str_url import str_url
from simplibs.validate.testing import assert_type_contract


def test_str_url_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_url,
        valid_values=[
            "http://example.com",
            "https://example.com/path?query=1#hash",
            "https://sub.domain.org/test",
        ],
        invalid_values=[
            "https://example.com\n",  # Trailing newline
            "",
            "ftp://example.com",
            "example.com",
            "https://example .com",
            "http://",
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )
