from typing import Any
from simplibs.types.primitive.float.direct.float_percentage import float_percentage
from simplibs.validate.testing import assert_type_contract


def test_float_percentage_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=float_percentage,
        valid_values=[
            0.0,
            50.0,
            99.9,
            100.0,
        ],
        invalid_values=[
            -0.0001,   # Fails on IN_RANGE
            100.0001,  # Fails on IN_RANGE
            -15.0,     # Fails on IN_RANGE
            150.0,     # Fails on IN_RANGE
            True,      # Fails on IS_INSTANCE (a bool is not a float)
        ],
        expected_error_name=[
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )


def test_float_percentage_rejects_nan(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=float_percentage,
        valid_values=[
            50.0,
        ],
        invalid_values=[
            float("nan"),
        ],
        expected_error_name="IS_FINITE_ERROR",
        check_value=False,
        verbose=False,
    )
