from typing import Any
from simplibs.types.primitive.float.direct.float_probability import float_probability
from simplibs.validate.testing import assert_type_contract


def test_float_probability_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=float_probability,
        valid_values=[
            0.0,
            0.5,
            0.99,
            1.0,
        ],
        invalid_values=[
            -0.0001,  # Fails on IN_RANGE
            1.0001,   # Fails on IN_RANGE
            -0.5,     # Fails on IN_RANGE
            1.5,      # Fails on IN_RANGE
            True,     # Fails on IS_INSTANCE (a bool is not a float)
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


def test_float_probability_rejects_nan(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=float_probability,
        valid_values=[
            0.5,
        ],
        invalid_values=[
            float("nan"),
        ],
        expected_error_name="IS_FINITE_ERROR",
        check_value=False,
        verbose=False,
    )
