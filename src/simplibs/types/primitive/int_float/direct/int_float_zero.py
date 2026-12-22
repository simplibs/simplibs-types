from typing import Annotated
from simplibs.rules import is_zero
from simplibs.rules import is_primitive_number


int_float_zero = Annotated[int | float, is_primitive_number & is_zero]
"""Validated type for a number (int or float) equal to zero.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `int` or `float` (a `bool` is not accepted).
    2. Value must be equal to 0.

Example:
    @validate_call
    def process(value: int_float_zero): ...
"""