from typing import Any
from simplibs.types.collection.tuple.parametrized.tuple_length_range import tuple_length_range
from simplibs.validate.testing import assert_type_contract


def test_tuple_length_range_contract(subtests: Any) -> None:
    one_to_three = tuple_length_range(1, 3)

    assert_type_contract(
        subtests,
        type_=one_to_three,
        valid_values=[
            (1,),
            (1, 2),
            (1, 2, 3),
        ],
        invalid_values=[
            (),
            (1, 2, 3, 4),
        ],
        expected_error_name="HAS_LENGTH_ERROR",
        verbose=False,
    )
