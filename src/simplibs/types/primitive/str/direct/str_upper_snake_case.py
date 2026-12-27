from typing import Annotated
from simplibs.rules import regex


str_upper_snake_case = Annotated[str, regex(r"[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)*", full_match=True)]
"""Validated type for an UPPER_SNAKE_CASE string.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `str`.
    2. Value must fully match the pattern
       `[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)*` —
       starts with an uppercase letter, followed by uppercase alphanumeric segments separated by single underscores (e.g. `MAX_RETRY_COUNT`).

Detailed description:
    Typical for constants; the lowercase counterpart is `str_snake_case`.

Example:
    @validate_call
    def process(value: str_upper_snake_case): ...
"""
