from typing import Any
from simplibs.types.primitive.float.direct.float_negative import float_negative
from simplibs.validate.testing import assert_type_contract


def test_float_negative_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=float_negative,
        valid_values=[
            -0.00001,
            -1.0,
            -1000.5,
        ],
        invalid_values=[
            0.0,      # Fails on LESS_THAN
            0.00001,  # Fails on LESS_THAN
            1.0,      # Fails on LESS_THAN
            True,     # Fails on IS_INSTANCE (a bool is not a float)
        ],
        expected_error_name=[
            "LESS_THAN_ERROR",
            "LESS_THAN_ERROR",
            "LESS_THAN_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )
