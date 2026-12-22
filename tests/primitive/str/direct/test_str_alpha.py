from typing import Any
from simplibs.types.primitive.str.direct.str_alpha import str_alpha
from simplibs.validate.testing import assert_type_contract


def test_str_alpha_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_alpha,
        valid_values=[
            "abc",
            "Python",
            "Hello",
        ],
        invalid_values=[
            "",
            "abc123",
            "hello world",
            "test!",
        ],
        expected_error_name="IS_ALPHA_ERROR",
        verbose=False,
    )
