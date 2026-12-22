from typing import Any
from simplibs.types.collection.tuple.parametrized.tuple_min_length import tuple_min_length
from simplibs.validate.testing import assert_type_contract


def test_tuple_min_length_contract(subtests: Any) -> None:
    min_two_tuple = tuple_min_length(2)

    assert_type_contract(
        subtests,
        type_=min_two_tuple,
        valid_values=[
            (1, 2),         # Length 2 >= 2
            (1, 2, 3),      # Length 3 >= 2
        ],
        invalid_values=[
            (),             # Length 0 < 2
            (1,),           # Length 1 < 2
        ],
        expected_error_name="HAS_LENGTH_ERROR",
        verbose=False,
    )
