from typing import Any
from simplibs.types.collection.dict.parametrized.dict_max_length import dict_max_length
from simplibs.validate.testing import assert_type_contract


def test_dict_max_length_contract(subtests: Any) -> None:
    max_two_dict = dict_max_length(2)

    assert_type_contract(
        subtests,
        type_=max_two_dict,
        valid_values=[
            {},                   # Length 0 <= 2
            {"a": 1},             # Length 1 <= 2
            {"a": 1, "b": 2},     # Length 2 <= 2
        ],
        invalid_values=[
            {"a": 1, "b": 2, "c": 3},  # Length 3 > 2
        ],
        expected_error_name="HAS_LENGTH_ERROR",
        verbose=False,
    )
