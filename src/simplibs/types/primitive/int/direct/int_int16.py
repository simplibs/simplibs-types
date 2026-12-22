from typing import Annotated
from simplibs.rules import in_range
from simplibs.rules import is_integer


int_int16 = Annotated[int, is_integer & in_range(-32768, 32767)]
"""Validated type for an integer in the signed 16-bit range.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `int` (a `bool` is not accepted).
    2. Value must lie within the inclusive range [-32768, 32767].

Example:
    @validate_call
    def process(value: int_int16): ...
"""
