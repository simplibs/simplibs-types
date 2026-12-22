from typing import Any
from typing import Annotated
from simplibs.rules import is_in
# Inners
from ..._validations import raise_one_of_requires_options_error
from simplibs.rules import is_integer


def int_one_of(*options: int) -> Any:
    """Validated type for an integer restricted to a fixed set of allowed
    values.

    Init Params:
        *options (int): The set of values the integer is allowed to equal.

    Validation pipeline:
        1. Value must be of type `int` (a `bool` is not accepted).
        2. Value must equal one of `options`.

    Detailed description:
        Called without any option it raises a `ParamError` (also catchable as
        `ValueError`), because such a type could never accept a value.

    Example:
        Level = int_one_of(1, 2, 3)

        @validate_call
        def process(value: Level): ...
    """
    if not options:
        raise_one_of_requires_options_error("int_one_of", "1, 2, 3")
    return Annotated[int, is_integer & is_in(options)]
