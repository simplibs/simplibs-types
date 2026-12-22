from typing import Any
import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.types.primitive._validations import raise_one_of_requires_options_error


@pytest.mark.parametrize(
    ("factory", "example"),
    [
        ("str_one_of", 'str_one_of("pending", "active")'),
        ("int_one_of", "int_one_of(1, 2, 3)"),
    ],
    ids=["str", "int"],
)
def test_raise_one_of_requires_options_error_contract(subtests: Any, factory: str, example: str) -> None:
    exc = assert_exception_function(
        subtests,
        raise_one_of_requires_options_error,
        invalid_params=(factory, example),
        exception_type=ParamError,
        error_name="TYPES_ONE_OF_REQUIRES_OPTIONS_ERROR",
        label=f"{factory}.*options",
        value=(),
        expected="at least one allowed value",
        problem=f"'{factory}' was called without any allowed value, so the type could never accept anything.",
        how_to_fix=(
            f"Pass at least one allowed value, for example {example}.",
            "If the allowed values are not known in advance, use the plain type instead.",
        ),
        exception=ValueError,
        verbose=False,
    )

    assert isinstance(exc, ValueError)
