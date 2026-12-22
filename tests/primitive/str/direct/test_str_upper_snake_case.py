from typing import Any
from simplibs.types.primitive.str.direct.str_upper_snake_case import str_upper_snake_case
from simplibs.validate.testing import assert_type_contract


def test_str_upper_snake_case_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_upper_snake_case,
        valid_values=[
            "MAX_SIZE",
            "A",
            "HTTP_2_PORT",
            "X1",
        ],
        invalid_values=[
            "",
            "max_size",
            "Max_Size",
            "MAX__SIZE",
            "_MAX",
            "MAX_",
            "1ABC",
            "MAX-SIZE",
            "MAX_SIZE\n",
            "MAX_٣",  # Non-ASCII digit
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )
