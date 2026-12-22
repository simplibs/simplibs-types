from typing import Any
from simplibs.types.collection.list.direct.list_unique import list_unique
from simplibs.validate.testing import assert_type_contract


def test_list_unique_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=list_unique,
        valid_values=[
            [],
            [1, 2, 3],
            ["a", "b", "c"],
        ],
        invalid_values=[
            [1, 1],
            ["a", "b", "a"],
            [True, True],
        ],
        expected_error_name="ALL_UNIQUE_ERROR",
        verbose=False,
    )
