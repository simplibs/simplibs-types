from typing import Annotated
from simplibs.rules import regex


str_hex = Annotated[str, regex(r"\A[0-9a-fA-F]+\Z")]
"""Validated type for a string of hexadecimal digits.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `str`.
    2. Value must fully match the pattern
       `\\A[0-9a-fA-F]+\\Z` —
       at least one hexadecimal digit (`0-9`, `a-f`, `A-F`) and nothing else — no `0x` or `#` prefix, no separators.

Detailed description:
    For a color with the leading `#` see `str_hex_color`.

Example:
    @validate_call
    def process(value: str_hex): ...
"""
