from typing import Annotated
from simplibs.rules import greater_than, is_even
from simplibs.rules import is_integer


int_positive_even = Annotated[int, is_integer & greater_than(0) & is_even]
"""Validated type for a positive, even integer.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `int` (a `bool` is not accepted).
    2. Value must be strictly greater than 0.
    3. Value must be even.

Example:
    @validate_call
    def process(value: int_positive_even): ...
"""