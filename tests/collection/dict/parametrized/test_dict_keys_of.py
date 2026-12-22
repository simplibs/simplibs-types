from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.rules import greater_than
from simplibs.types.primitive.str.direct.str_slug import str_slug
from simplibs.types.collection.dict.parametrized.dict_keys_of import dict_keys_of
from simplibs.validate.testing import assert_type_contract


def test_dict_keys_of_contract(subtests: Any) -> None:
    positive = dict_keys_of(greater_than(0))

    assert_type_contract(
        subtests,
        type_=positive,
        valid_values=[
            {},
            {1: "a"},
            {1: "a", 2: "b"},
        ],
        invalid_values=[
            {0: "a"},
            {-1: "a"},
            {1: "a", -2: "b"},
        ],
        expected_error_name="GREATER_THAN_ERROR",
        check_value=False,
        verbose=False,
    )


def test_dict_keys_of_nested_validated_type_contract(subtests: Any) -> None:
    nested = dict_keys_of(str_slug)

    assert_type_contract(
        subtests,
        type_=nested,
        valid_values=[
            {},
            {"a": 1},
            {"my-key": 1, "other": 2},
        ],
        invalid_values=[
            {"A": 1},
            {"ok": 1, "Not Ok": 2},
            {"": 1},
        ],
        expected_error_name="REGEX_ERROR",
        check_value=False,
        verbose=False,
    )


def test_dict_keys_of_rejects_a_bare_callable() -> None:
    with pytest.raises(ParamError):
        dict_keys_of(lambda key: bool(key))
