from typing import Any
from simplibs.types.primitive.float.direct.float_zero import float_zero
from simplibs.validate.testing import assert_type_contract


def test_float_zero_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=float_zero,
        valid_values=[
            0.0,
            -0.0,
        ],
        invalid_values=[
            0.00001,   # Fails on IS_ZERO
            -0.00001,  # Fails on IS_ZERO
            1.0,       # Fails on IS_ZERO
            -1.0,      # Fails on IS_ZERO
            True,      # Fails on IS_INSTANCE (a bool is not a float)
        ],
        expected_error_name=[
            "IS_ZERO_ERROR",
            "IS_ZERO_ERROR",
            "IS_ZERO_ERROR",
            "IS_ZERO_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )
