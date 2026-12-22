from typing import Annotated
from simplibs.rules import negate, is_zero
from simplibs.rules import is_primitive_number


int_float_not_zero = Annotated[int | float, is_primitive_number & negate(is_zero)]
"""Validated type for a number (int or float) that is not zero.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `int` or `float` (a `bool` is not accepted).
    2. Value must not be equal to 0 (negated `is_zero`).

Example:
    @validate_call
    def process(value: int_float_not_zero): ...
"""
