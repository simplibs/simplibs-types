from typing import Any
from simplibs.types.primitive.float.parametrized.float_ge import float_ge
from simplibs.validate.testing import assert_type_contract


def test_float_ge_contract(subtests: Any) -> None:
    ge_zero = float_ge(0.0)

    assert_type_contract(
        subtests,
        type_=ge_zero,
        valid_values=[
            0.0,
            0.1,
            100.5,
        ],
        invalid_values=[
            -0.1,   # Fails on GREATER_OR_EQUAL
            -10.0,  # Fails on GREATER_OR_EQUAL
            True,   # Fails on IS_INSTANCE (a bool is not a float)
        ],
        expected_error_name=[
            "GREATER_OR_EQUAL_ERROR",
            "GREATER_OR_EQUAL_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )
