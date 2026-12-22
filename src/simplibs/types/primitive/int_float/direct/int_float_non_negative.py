from typing import Annotated
from simplibs.rules import greater_or_equal
from simplibs.rules import is_primitive_number


int_float_non_negative = Annotated[int | float, is_primitive_number & greater_or_equal(0)]
"""Validated type for a non-negative number (int or float, zero or
positive).

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `int` or `float` (a `bool` is not accepted).
    2. Value must be greater than or equal to 0.

Example:
    @validate_call
    def process(value: int_float_non_negative): ...
"""