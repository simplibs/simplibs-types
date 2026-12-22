from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.types.primitive.str.parametrized.str_one_of import str_one_of
from simplibs.validate.testing import assert_type_contract


def test_str_one_of_contract(subtests: Any) -> None:
    status = str_one_of("pending", "active", "closed")

    assert_type_contract(
        subtests,
        type_=status,
        valid_values=[
            "pending",
            "active",
            "closed",
        ],
        invalid_values=[
            "",
            "PENDING",
            "unknown",
        ],
        expected_error_name="IS_IN_ERROR",
        verbose=False,
    )


def test_str_one_of_requires_at_least_one_option() -> None:
    with pytest.raises(ParamError):
        str_one_of()
