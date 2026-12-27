from typing import Annotated
from simplibs.rules import regex


str_uuid = Annotated[str, regex(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}", full_match=True)]
"""Validated type for a string in canonical UUID format.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `str`.
    2. Value must fully match the canonical UUID pattern
       (8-4-4-4-12 hexadecimal digit groups separated by hyphens).

Example:
    @validate_call
    def process(value: str_uuid): ...
"""