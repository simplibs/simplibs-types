from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.rules import greater_than
from simplibs.types.collection.tuple.parametrized.tuple_of import tuple_of
from simplibs.types.primitive.int.direct.int_positive import int_positive
from simplibs.validate.testing import assert_type_contract


def test_tuple_of_contract(subtests: Any) -> None:
    positive_int_tuple = tuple_of(greater_than(0))

    assert_type_contract(
        subtests,
        type_=positive_int_tuple,
        valid_values=[
            (),             # Empty tuple vacuously satisfies for_each
            (1,),
            (1, 2, 100),
        ],
        invalid_values=[
            (0,),           # 0 is not > 0
            (-1, 2, 3),     # -1 is not > 0
            (1, 2, -5),     # -5 is not > 0
        ],
        expected_error_name="GREATER_THAN_ERROR",
        check_value=False,
        verbose=False,
    )


def test_tuple_of_nested_validated_type_contract(subtests: Any) -> None:
    positive_tuple = tuple_of(int_positive)

    assert_type_contract(
        subtests,
        type_=positive_tuple,
        valid_values=[
            (),
            (1,),
            (1, 2, 100),
        ],
        invalid_values=[
            (0,),
            (-1,),
            (1, 2, -5),
        ],
        expected_error_name="GREATER_THAN_ERROR",
        check_value=False,
        verbose=False,
    )


def test_tuple_of_rejects_a_bare_callable() -> None:
    with pytest.raises(ParamError):
        tuple_of(lambda item: item > 0)
