from typing import Any
from simplibs.types.primitive.bool.direct.bool_false import bool_false
from simplibs.validate.testing import assert_type_contract


def test_bool_false_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=bool_false,
        valid_values=[
            False,
        ],
        invalid_values=[
            True,  # Fails on IS_FALSE
            1,     # Fails on IS_INSTANCE (an int is not a bool)
            0,     # Fails on IS_INSTANCE
        ],
        expected_error_name=[
            "IS_FALSE_ERROR",
            "IS_INSTANCE_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )
