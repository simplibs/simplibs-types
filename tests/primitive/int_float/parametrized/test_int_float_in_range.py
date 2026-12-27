from typing import Any
import pytest
from simplibs.types.primitive.int_float.parametrized.int_float_in_range import int_float_in_range
from simplibs.validate.testing import assert_type_contract


def test_int_float_in_range_contract(subtests: Any) -> None:
    score_range = int_float_in_range(0, 100)

    assert_type_contract(
        subtests,
        type_=score_range,
        valid_values=[
            0,         # int min
            0.0,       # float min
            50,        # int middle
            50.5,      # float middle
            100,       # int max
            100.0,     # float max
        ],
        invalid_values=[
            -1,     # Fails on IN_RANGE
            -0.1,   # Fails on IN_RANGE
            101,    # Fails on IN_RANGE
            100.1,  # Fails on IN_RANGE
            True,   # Fails on IS_PRIMITIVE_NUMBER (a bool is not a number)
            False,  # Fails on IS_PRIMITIVE_NUMBER
        ],
        expected_error_name=[
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
            "IS_PRIMITIVE_NUMBER_ERROR",
        ],
        verbose=False,
    )


def test_int_float_in_range_rejects_nan(subtests: Any) -> None:
    score_range = int_float_in_range(0, 100)
    assert_type_contract(
        subtests,
        type_=score_range,
        valid_values=[
            50,
        ],
        invalid_values=[
            float("nan"),
        ],
        expected_error_name="IN_RANGE_ERROR",
        check_value=False,
        verbose=False,
    )


@pytest.mark.parametrize("bounds", [(float("nan"), 10), (0.0, float("nan"))])
def test_int_float_in_range_refuses_a_nan_bound(bounds: tuple) -> None:
    with pytest.raises(ValueError) as info:
        int_float_in_range(*bounds)

    assert info.value.error_name == "RULES_NAN_BOUND_ERROR"
