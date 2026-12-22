from typing import Any
from simplibs.types.primitive.float.direct.float_latitude import float_latitude
from simplibs.validate.testing import assert_type_contract


def test_float_latitude_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=float_latitude,
        valid_values=[
            -90.0,
            0.0,
            50.0755,
            90.0,
        ],
        invalid_values=[
            -90.0001,  # Fails on IN_RANGE
            90.0001,   # Fails on IN_RANGE
            -180.0,    # Fails on IN_RANGE
            180.0,     # Fails on IN_RANGE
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


def test_float_latitude_rejects_nan(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=float_latitude,
        valid_values=[
            45.0,
        ],
        invalid_values=[
            float("nan"),
        ],
        expected_error_name="IS_FINITE_ERROR",
        check_value=False,
        verbose=False,
    )
