from typing import Any
from simplibs.types.primitive.float.direct.float_non_negative import float_non_negative
from simplibs.validate.testing import assert_type_contract


def test_float_non_negative_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=float_non_negative,
        valid_values=[
            0.0,
            0.00001,
            42.0,
        ],
        invalid_values=[
            -0.00001,  # Fails on GREATER_OR_EQUAL
            -1.0,      # Fails on GREATER_OR_EQUAL
            -100.0,    # Fails on GREATER_OR_EQUAL
            True,      # Fails on IS_INSTANCE (a bool is not a float)
        ],
        expected_error_name=[
            "GREATER_OR_EQUAL_ERROR",
            "GREATER_OR_EQUAL_ERROR",
            "GREATER_OR_EQUAL_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )
