from typing import Any
from simplibs.types.primitive.str.direct.str_not_empty import str_not_empty
from simplibs.validate.testing import assert_type_contract


def test_str_not_empty_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_not_empty,
        valid_values=[
            "a",
            " ",
            "hello",
        ],
        invalid_values=[
            "",
        ],
        expected_error_name="NOT_EMPTY_ERROR",
        verbose=False,
    )
