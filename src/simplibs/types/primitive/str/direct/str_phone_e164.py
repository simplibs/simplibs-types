from typing import Annotated
from simplibs.rules import regex


str_phone_e164 = Annotated[str, regex(r"\+[1-9][0-9]{1,14}", full_match=True)]
"""Validated type for a phone number in the E.164 format.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `str`.
    2. Value must fully match the pattern
       `\\+[1-9][0-9]{1,14}` —
       a `+`, a country code not starting with zero and up to 15 digits in total, with no spaces or separators (e.g. `+420123456789`).

Detailed description:
    The check is structural only — it does not know which country codes
    or numbers actually exist.

Example:
    @validate_call
    def process(value: str_phone_e164): ...
"""
