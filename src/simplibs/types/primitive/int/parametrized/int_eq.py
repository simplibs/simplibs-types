from typing import Any
from typing import Annotated
from simplibs.rules import equals
from simplibs.rules import is_integer


def int_eq(expected: int) -> Any:
    """Validated type for an integer equal to a specific expected value.

    Init Params:
        expected (int): The value the integer must equal.

    Validation pipeline:
        1. Value must be of type `int` (a `bool` is not accepted).
        2. Value must equal `expected`.

    Example:
        MustBeSeven = int_eq(7)

        @validate_call
        def process(value: MustBeSeven): ...
    """
    return Annotated[int, is_integer & equals(expected)]