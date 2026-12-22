from typing import Any
from simplibs.types.collection.set.parametrized.set_length import set_length
from simplibs.validate.testing import assert_type_contract


def test_set_length_contract(subtests: Any) -> None:
    two_item_set = set_length(2)

    assert_type_contract(
        subtests,
        type_=two_item_set,
        valid_values=[
            {1, 2},
            {"a", "b"},
        ],
        invalid_values=[
            set(),           # Length 0 != 2
            {1},             # Length 1 != 2
            {1, 2, 3},       # Length 3 != 2
        ],
        expected_error_name="HAS_LENGTH_ERROR",
        verbose=False,
    )
