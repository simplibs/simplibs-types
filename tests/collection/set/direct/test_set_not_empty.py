from typing import Any
from simplibs.types.collection.set.direct.set_not_empty import set_not_empty
from simplibs.validate.testing import assert_type_contract


def test_set_not_empty_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=set_not_empty,
        valid_values=[
            {1},
            {"a", "b"},
            {True, False},
        ],
        invalid_values=[
            set(),  # Empty set
        ],
        expected_error_name="NOT_EMPTY_ERROR",
        verbose=False,
    )
