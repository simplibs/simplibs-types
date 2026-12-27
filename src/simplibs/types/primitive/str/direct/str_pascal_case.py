from typing import Annotated
from simplibs.rules import regex


str_pascal_case = Annotated[str, regex(r"[A-Z][a-zA-Z0-9]*", full_match=True)]
"""Validated type for a PascalCase string.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `str`.
    2. Value must fully match the pattern
       `[A-Z][a-zA-Z0-9]*` —
       starts with an uppercase letter and continues with letters and digits only (e.g. `MyClassName`).

Detailed description:
    Words are not checked, so a single capitalized word such as `Name` and
    strings with acronyms such as `HTTPServer` are accepted too.

Example:
    @validate_call
    def process(value: str_pascal_case): ...
"""
