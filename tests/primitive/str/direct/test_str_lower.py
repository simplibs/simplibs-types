from typing import Any
from simplibs.types.primitive.str.direct.str_lower import str_lower
from simplibs.validate.testing import assert_type_contract


def test_str_lower_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_lower,
        valid_values=[
            "hello",
            "hello world 123!",
            "abc",
        ],
        invalid_values=[
            "",
            "Hello",
            "HELLO",
            "helloWorld",
        ],
        expected_error_name="IS_LOWERCASE_ERROR",
        verbose=False,
    )
