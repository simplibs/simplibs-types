from typing import Any
from simplibs.types.primitive.str.parametrized.str_contains import str_contains
from simplibs.validate.testing import assert_type_contract


def test_str_contains_contract(subtests: Any) -> None:
    must_mention_error = str_contains("error")

    assert_type_contract(
        subtests,
        type_=must_mention_error,
        valid_values=[
            "error",
            "internal error occurred",
            "syntax_error_log",
        ],
        invalid_values=[
            "",
            "ERROR",  # Case-sensitive check
            "warning",
        ],
        expected_error_name="CONTAINS_ERROR",
        verbose=False,
    )
