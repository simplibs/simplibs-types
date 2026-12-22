from typing import Any
from typing import Annotated
from simplibs.rules import greater_than
from simplibs.rules import is_integer


def int_gt(threshold: int) -> Any:
    """Validated type for an integer strictly greater than a given threshold.

    Init Params:
        threshold (int): The exclusive lower bound.

    Validation pipeline:
        1. Value must be of type `int` (a `bool` is not accepted).
        2. Value must be strictly greater than `threshold`.

    Example:
        AboveZero = int_gt(0)

        @validate_call
        def process(value: AboveZero): ...
    """
    return Annotated[int, is_integer & greater_than(threshold)]