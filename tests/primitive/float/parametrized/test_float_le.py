from typing import Any
from simplibs.types.primitive.float.parametrized.float_le import float_le
from simplibs.validate.testing import assert_type_contract


def test_float_le_contract(subtests: Any) -> None:
    le_hundred = float_le(100.0)

    assert_type_contract(
        subtests,
        type_=le_hundred,
        valid_values=[
            -10.0,
            0.0,
            100.0,
        ],
        invalid_values=[
            100.1,  # Fails on LESS_OR_EQUAL
            200.0,  # Fails on LESS_OR_EQUAL
            True,   # Fails on IS_INSTANCE (a bool is not a float)
        ],
        expected_error_name=[
            "LESS_OR_EQUAL_ERROR",
            "LESS_OR_EQUAL_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )
