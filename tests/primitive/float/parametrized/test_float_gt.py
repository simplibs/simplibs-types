from typing import Any
from simplibs.types.primitive.float.parametrized.float_gt import float_gt
from simplibs.validate.testing import assert_type_contract


def test_float_gt_contract(subtests: Any) -> None:
    gt_zero = float_gt(0.0)

    assert_type_contract(
        subtests,
        type_=gt_zero,
        valid_values=[
            0.1,
            1.0,
            100.5,
        ],
        invalid_values=[
            0.0,    # Fails: strictly greater than 0.0 required
            -0.1,   # Fails on GREATER_THAN
            -10.0,  # Fails on GREATER_THAN
            True,   # Fails on IS_INSTANCE (a bool is not a float)
        ],
        expected_error_name=[
            "GREATER_THAN_ERROR",
            "GREATER_THAN_ERROR",
            "GREATER_THAN_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )
