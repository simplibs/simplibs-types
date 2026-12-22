from typing import Annotated
from simplibs.rules import is_zero
from simplibs.rules import is_integer


int_zero = Annotated[int, is_integer & is_zero]
"""Validated type for an integer equal to zero.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `int` (a `bool` is not accepted).
    2. Value must be equal to 0.

Example:
    @validate_call
    def process(value: int_zero): ...
"""