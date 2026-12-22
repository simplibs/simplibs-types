from typing import Any
from simplibs.types.primitive.str.direct.str_hostname import str_hostname
from simplibs.validate.testing import assert_type_contract


def test_str_hostname_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_hostname,
        valid_values=[
            "localhost",
            "example.com",
            "sub.domain.example.org",
            "a-b.example.com",
            "xn--nxasmq6b.example",
            "123.example.com",
            "a",
        ],
        invalid_values=[
            "",
            "-bad.com",
            "bad-.com",
            "bad..com",
            ".bad.com",
            "bad.com.",
            "under_score.com",
            "with space.com",
            "a" * 64 + ".com",
            ".".join(["a" * 63] * 4),
            "example.com\n",
            "host٣.example.com",  # Non-ASCII digit
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )
