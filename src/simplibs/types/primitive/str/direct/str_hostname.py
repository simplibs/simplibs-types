from typing import Annotated
from simplibs.rules import regex


str_hostname = Annotated[str, regex(r"(?=.{1,253}\Z)[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)*", full_match=True)]
"""Validated type for a hostname string.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `str`.
    2. Value must fully match the pattern
       `(?=.{1,253}\\Z)[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?(?:\\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)*` —
       at most 253 characters in dot-separated labels of 1–63 letters, digits and inner hyphens (RFC 1123), e.g. `localhost` or `api.example.com`.

Detailed description:
    A trailing dot, underscores and non-ASCII characters are rejected
    (internationalized names are expected in their `xn--` form). The check
    is structural only — it does not look the name up.

Example:
    @validate_call
    def process(value: str_hostname): ...
"""
