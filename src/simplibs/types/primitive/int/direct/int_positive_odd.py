from typing import Annotated
from simplibs.rules import greater_than, is_odd
from simplibs.rules import is_integer


int_positive_odd = Annotated[int, is_integer & greater_than(0) & is_odd]
"""Validated type for a positive, odd integer.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `int` (a `bool` is not accepted).
    2. Value must be strictly greater than 0.
    3. Value must be odd.

Example:
    @validate_call
    def process(value: int_positive_odd): ...
"""