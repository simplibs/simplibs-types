from typing import NoReturn
from simplibs.exception import ParamError


def raise_one_of_requires_options_error(
    factory: str,
    example: str,
) -> NoReturn:
    """Raise the error of a `*_one_of` factory that was called without any allowed value.

    Args:
        factory: The name of the factory that was called.
        example: A call of the factory with example values, shown in the advice.

    Raises:
        ParamError: Always (also catchable as `ValueError`).
    """

    # 1. Put together what is specific to the case
    problem = f"'{factory}' was called without any allowed value, so the type could never accept anything."

    # 2. Raise the card
    raise ParamError(
        error_name="TYPES_ONE_OF_REQUIRES_OPTIONS_ERROR",
        label=f"{factory}.*options",
        value=(),
        expected="at least one allowed value",
        problem=problem,
        how_to_fix=(
            f"Pass at least one allowed value, for example {example}.",
            "If the allowed values are not known in advance, use the plain type instead.",
        ),
        exception=ValueError,
    )


_DESIGN_NOTES = """
# raise_one_of_requires_options_error — the card of an empty `*_one_of`

## Purpose
Raised by `str_one_of` and `int_one_of` when they are called without a single allowed value: such a type
would silently refuse every value. The factories keep the condition (`if not options:`) in view and call
this raiser under it, so the text of the card is written in one place for both of them.
"""
