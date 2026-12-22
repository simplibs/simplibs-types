from typing import Any
from simplibs.types.primitive.float.direct.float_positive import float_positive
from simplibs.validate.testing import assert_type_contract


def test_float_positive_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=float_positive,
        valid_values=[
            0.00001,
            1.0,
            100.5,
        ],
        invalid_values=[
            0.0,       # Fails on GREATER_THAN
            -0.00001,  # Fails on GREATER_THAN
            -1.0,      # Fails on GREATER_THAN
            True,      # Fails on IS_INSTANCE (a bool is not a float)
        ],
        expected_error_name=[
            "GREATER_THAN_ERROR",
            "GREATER_THAN_ERROR",
            "GREATER_THAN_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )
