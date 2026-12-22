from typing import Any
from simplibs.types.primitive.float.direct.float_longitude import float_longitude
from simplibs.validate.testing import assert_type_contract


def test_float_longitude_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=float_longitude,
        valid_values=[
            -180.0,
            0.0,
            14.4378,
            180.0,
        ],
        invalid_values=[
            -180.0001,  # Fails on IN_RANGE
            180.0001,   # Fails on IN_RANGE
            True,       # Fails on IS_INSTANCE (a bool is not a float)
        ],
        expected_error_name=[
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )


def test_float_longitude_rejects_nan(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=float_longitude,
        valid_values=[
            90.0,
        ],
        invalid_values=[
            float("nan"),
        ],
        expected_error_name="IS_FINITE_ERROR",
        check_value=False,
        verbose=False,
    )
