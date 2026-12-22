from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.rules import greater_than
from simplibs.types.primitive.int.direct.int_positive import int_positive
from simplibs.types.collection.dict.parametrized.dict_values_of import dict_values_of
from simplibs.validate.testing import assert_type_contract


def test_dict_values_of_contract(subtests: Any) -> None:
    positive = dict_values_of(greater_than(0))

    assert_type_contract(
        subtests,
        type_=positive,
        valid_values=[
            {},
            {"a": 1},
            {"a": 1, "b": 5},
        ],
        invalid_values=[
            {"a": 0},
            {"a": -1},
            {"a": 1, "b": -2},
        ],
        expected_error_name="GREATER_THAN_ERROR",
        check_value=False,
        verbose=False,
    )


def test_dict_values_of_nested_validated_type_contract(subtests: Any) -> None:
    nested = dict_values_of(int_positive)

    assert_type_contract(
        subtests,
        type_=nested,
        valid_values=[
            {},
            {"a": 1},
            {"a": 1, "b": 5},
        ],
        invalid_values=[
            {"a": 0},
            {"a": -1},
            {"a": 1, "b": -2},
        ],
        expected_error_name="GREATER_THAN_ERROR",
        check_value=False,
        verbose=False,
    )


def test_dict_values_of_rejects_a_bare_callable() -> None:
    with pytest.raises(ParamError):
        dict_values_of(lambda value: bool(value))
