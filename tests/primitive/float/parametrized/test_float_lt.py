from typing import Any
from simplibs.types.primitive.float.parametrized.float_lt import float_lt
from simplibs.validate.testing import assert_type_contract


def test_float_lt_contract(subtests: Any) -> None:
    lt_hundred = float_lt(100.0)

    assert_type_contract(
        subtests,
        type_=lt_hundred,
        valid_values=[
            -10.0,
            0.0,
            99.9,
        ],
        invalid_values=[
            100.0,  # Fails: strictly less than 100.0 required
            100.1,  # Fails on LESS_THAN
            True,   # Fails on IS_INSTANCE (a bool is not a float)
        ],
        expected_error_name=[
            "LESS_THAN_ERROR",
            "LESS_THAN_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )
