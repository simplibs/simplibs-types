from typing import Annotated
from simplibs.rules import in_range
from simplibs.rules import is_integer


int_uint64 = Annotated[int, is_integer & in_range(0, 18446744073709551615)]
"""Validated type for an integer in the unsigned 64-bit range.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `int` (a `bool` is not accepted).
    2. Value must lie within the inclusive range [0, 18446744073709551615].

Example:
    @validate_call
    def process(value: int_uint64): ...
"""
