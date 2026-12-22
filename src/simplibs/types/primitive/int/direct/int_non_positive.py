from typing import Annotated
from simplibs.rules import less_or_equal
from simplibs.rules import is_integer


int_non_positive = Annotated[int, is_integer & less_or_equal(0)]
"""Validated type for a non-positive integer (zero or negative).

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `int` (a `bool` is not accepted).
    2. Value must be less than or equal to 0.

Example:
    @validate_call
    def process(value: int_non_positive): ...
"""