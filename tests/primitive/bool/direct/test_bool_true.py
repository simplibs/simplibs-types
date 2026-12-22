from typing import Any
from simplibs.types.primitive.bool.direct.bool_true import bool_true
from simplibs.validate.testing import assert_type_contract


def test_bool_true_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=bool_true,
        valid_values=[
            True,
        ],
        invalid_values=[
            False,  # Fails on IS_TRUE
            1,      # Fails on IS_INSTANCE (an int is not a bool)
            0,      # Fails on IS_INSTANCE
        ],
        expected_error_name=[
            "IS_TRUE_ERROR",
            "IS_INSTANCE_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )
