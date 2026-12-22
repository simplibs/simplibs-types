from typing import Any
from simplibs.types.primitive.float.parametrized.float_in_range import float_in_range
from simplibs.validate.testing import assert_type_contract


def test_float_in_range_contract(subtests: Any) -> None:
    unit_range = float_in_range(0.0, 1.0)

    assert_type_contract(
        subtests,
        type_=unit_range,
        valid_values=[
            0.0,         # Inclusive min
            0.5,
            1.0,         # Inclusive max
        ],
        invalid_values=[
            -0.1,  # Less than min
            1.1,   # Greater than max
            True,  # Fails on IS_INSTANCE (a bool is not a float)
        ],
        expected_error_name=[
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )


def test_float_in_range_rejects_nan(subtests: Any) -> None:
    unit_range = float_in_range(0.0, 1.0)
    assert_type_contract(
        subtests,
        type_=unit_range,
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
