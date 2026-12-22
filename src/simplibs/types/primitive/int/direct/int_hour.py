from typing import Annotated
from simplibs.rules import in_range
from simplibs.rules import is_integer


int_hour = Annotated[int, is_integer & in_range(0, 23)]
"""Validated type for an integer representing an hour (24-hour clock).

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `int` (a `bool` is not accepted).
    2. Value must lie within the inclusive range [0, 23].

Example:
    @validate_call
    def process(value: int_hour): ...
"""