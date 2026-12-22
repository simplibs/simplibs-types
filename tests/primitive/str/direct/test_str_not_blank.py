from typing import Any
from simplibs.types.primitive.str.direct.str_not_blank import str_not_blank
from simplibs.validate.testing import assert_type_contract


def test_str_not_blank_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_not_blank,
        valid_values=[
            "a",
            "  hello  ",
            "123",
        ],
        invalid_values=[
            "",
            " ",
            "   \t\n  ",
        ],
        expected_error_name="NOT_BLANK_ERROR",
        verbose=False,
    )
