from typing import Annotated
from simplibs.rules import less_than
from simplibs.rules import is_primitive_number


int_float_negative = Annotated[int | float, is_primitive_number & less_than(0)]
"""Validated type for a negative number (int or float, strictly less
than zero).

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `int` or `float` (a `bool` is not accepted).
    2. Value must be strictly less than 0.

Example:
    @validate_call
    def process(value: int_float_negative): ...
"""