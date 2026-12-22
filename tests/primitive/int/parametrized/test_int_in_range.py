from typing import Any
from simplibs.types.primitive.int.parametrized.int_in_range import int_in_range
from simplibs.validate.testing import assert_type_contract


def test_int_in_range_contract(subtests: Any) -> None:
    score_range = int_in_range(0, 100)

    assert_type_contract(
        subtests,
        type_=score_range,
        valid_values=[
            0,         # Inclusive min
            50,
            100,       # Inclusive max
        ],
        invalid_values=[
            -1,     # Less than min
            101,    # Greater than max
            True,   # Fails on IS_INTEGER (a bool is not a number)
            False,  # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
