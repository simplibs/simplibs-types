from typing import Any
from simplibs.types.primitive.int.parametrized.int_gt import int_gt
from simplibs.validate.testing import assert_type_contract


def test_int_gt_contract(subtests: Any) -> None:
    gt_zero = int_gt(0)

    assert_type_contract(
        subtests,
        type_=gt_zero,
        valid_values=[
            1,
            10,
            100,
        ],
        invalid_values=[
            0,      # Fails: strictly greater than 0 required
            -1,     # Fails on GREATER_THAN
            -10,    # Fails on GREATER_THAN
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "GREATER_THAN_ERROR",
            "GREATER_THAN_ERROR",
            "GREATER_THAN_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
