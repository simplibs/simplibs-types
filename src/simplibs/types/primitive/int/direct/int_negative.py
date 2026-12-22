from typing import Annotated
from simplibs.rules import less_than
from simplibs.rules import is_integer


int_negative = Annotated[int, is_integer & less_than(0)]
"""Validated type for a negative integer (strictly less than zero).

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `int` (a `bool` is not accepted).
    2. Value must be strictly less than 0.

Example:
    @validate_call
    def process(value: int_negative): ...
"""