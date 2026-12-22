from typing import Any
from simplibs.types.collection.dict.parametrized.dict_length_range import dict_length_range
from simplibs.validate.testing import assert_type_contract


def test_dict_length_range_contract(subtests: Any) -> None:
    one_to_three = dict_length_range(1, 3)

    assert_type_contract(
        subtests,
        type_=one_to_three,
        valid_values=[
            {"a": 1},
            {"a": 1, "b": 2},
            {"a": 1, "b": 2, "c": 3},
        ],
        invalid_values=[
            {},
            {"a": 1, "b": 2, "c": 3, "d": 4},
        ],
        expected_error_name="HAS_LENGTH_ERROR",
        verbose=False,
    )
