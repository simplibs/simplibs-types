from typing import Annotated
from simplibs.rules import regex


str_camel_case = Annotated[str, regex(r"\A[a-z][a-zA-Z0-9]*\Z")]
"""Validated type for a camelCase string.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `str`.
    2. Value must fully match the pattern
       `\\A[a-z][a-zA-Z0-9]*\\Z` —
       starts with a lowercase letter and continues with letters and digits only (e.g. `myVariableName`).

Detailed description:
    Words are not checked, so a single lowercase word such as `name` and
    strings with acronyms such as `myHTTPServer` are accepted too.

Example:
    @validate_call
    def process(value: str_camel_case): ...
"""
