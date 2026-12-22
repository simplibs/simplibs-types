from typing import Any
from simplibs.types.primitive.str.direct.str_upper import str_upper
from simplibs.validate.testing import assert_type_contract


def test_str_upper_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_upper,
        valid_values=[
            "HELLO",
            "HELLO WORLD 123!",
            "ABC",
        ],
        invalid_values=[
            "",
            "Hello",
            "hello",
            "HELLo",
        ],
        expected_error_name="IS_UPPERCASE_ERROR",
        verbose=False,
    )
