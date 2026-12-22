from typing import Any
from simplibs.types.primitive.str.direct.str_empty import str_empty
from simplibs.validate.testing import assert_type_contract


def test_str_empty_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_empty,
        valid_values=[
            "",
        ],
        invalid_values=[
            " ",
            "a",
            "hello",
        ],
        expected_error_name="IS_EMPTY_ERROR",
        verbose=False,
    )
