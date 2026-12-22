from typing import Annotated
from simplibs.rules import regex


str_hex_color = Annotated[str, regex(r"\A#[0-9a-fA-F]{6}\Z")]
"""Validated type for a string in 6-digit hex color format.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `str`.
    2. Value must fully match the pattern `\\A#[0-9a-fA-F]{6}\\Z` (a `#`
       followed by exactly 6 hexadecimal digits).

Example:
    @validate_call
    def process(value: str_hex_color): ...
"""