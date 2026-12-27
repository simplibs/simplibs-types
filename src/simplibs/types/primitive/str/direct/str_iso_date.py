from typing import Annotated
from simplibs.rules import regex


str_iso_date = Annotated[str, regex(r"[0-9]{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12][0-9]|3[01])", full_match=True)]
"""Validated type for a date string in the ISO 8601 format `YYYY-MM-DD`.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `str`.
    2. Value must fully match the pattern
       `[0-9]{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12][0-9]|3[01])` —
       four-digit year, month `01`–`12` and day `01`–`31`, separated by hyphens (e.g. `2026-12-20`).

Detailed description:
    Only the shape is checked, not the calendar: `2023-02-31` is accepted.
    Parse the value with `datetime.date.fromisoformat` where a real date is
    required.

Example:
    @validate_call
    def process(value: str_iso_date): ...
"""
