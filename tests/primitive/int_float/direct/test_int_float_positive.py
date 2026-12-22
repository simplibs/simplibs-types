from typing import Any
from simplibs.types.primitive.int_float.direct.int_float_positive import int_float_positive
from simplibs.validate.testing import assert_type_contract


def test_int_float_positive_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_float_positive,
        valid_values=[
            1,
            100,
            0.00001,
            123.45,
        ],
        invalid_values=[
            0,        # Fails on GREATER_THAN
            0.0,      # Fails on GREATER_THAN
            -1,       # Fails on GREATER_THAN
            -123.45,  # Fails on GREATER_THAN
            True,     # Fails on IS_PRIMITIVE_NUMBER (a bool is not a number)
            False,    # Fails on IS_PRIMITIVE_NUMBER
        ],
        expected_error_name=[
            "GREATER_THAN_ERROR",
            "GREATER_THAN_ERROR",
            "GREATER_THAN_ERROR",
            "GREATER_THAN_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
        ],
        verbose=False,
    )
