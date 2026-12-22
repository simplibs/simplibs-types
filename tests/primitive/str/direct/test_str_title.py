from typing import Any
from simplibs.types.primitive.str.direct.str_title import str_title
from simplibs.validate.testing import assert_type_contract


def test_str_title_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_title,
        valid_values=[
            "Hello World",
            "Python Programming",
            "Title Case Test",
        ],
        invalid_values=[
            "",
            "hello world",
            "HELLO WORLD",
            "Hello world",
        ],
        expected_error_name="IS_TITLECASE_ERROR",
        verbose=False,
    )
