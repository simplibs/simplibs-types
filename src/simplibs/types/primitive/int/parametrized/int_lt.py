from typing import Any
from typing import Annotated
from simplibs.rules import less_than
from simplibs.rules import is_integer


def int_lt(threshold: int) -> Any:
    """Validated type for an integer strictly less than a given threshold.

    Init Params:
        threshold (int): The exclusive upper bound.

    Validation pipeline:
        1. Value must be of type `int` (a `bool` is not accepted).
        2. Value must be strictly less than `threshold`.

    Example:
        BelowHundred = int_lt(100)

        @validate_call
        def process(value: BelowHundred): ...
    """
    return Annotated[int, is_integer & less_than(threshold)]