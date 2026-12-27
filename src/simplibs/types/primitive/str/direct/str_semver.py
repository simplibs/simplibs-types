from typing import Annotated
from simplibs.rules import regex


str_semver = Annotated[str, regex(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?:-((?:0|[1-9][0-9]*|[0-9]*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0|[1-9][0-9]*|[0-9]*[a-zA-Z-][0-9a-zA-Z-]*))*))?(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?", full_match=True)]
"""Validated type for a semantic version string.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `str`.
    2. Value must fully match the pattern
       `(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)(?:-((?:0|[1-9][0-9]*|[0-9]*[a-zA-Z-][0-9a-zA-Z-]*)(?:\\.(?:0|[1-9][0-9]*|[0-9]*[a-zA-Z-][0-9a-zA-Z-]*))*))?(?:\\+([0-9a-zA-Z-]+(?:\\.[0-9a-zA-Z-]+)*))?` —
       the official semver.org 2.0.0 grammar: `MAJOR.MINOR.PATCH` without leading zeros, optionally followed by `-prerelease` and `+build` (e.g. `1.4.0-rc.1+build.7`).

Detailed description:
    A leading `v` (as in `v1.4.0`) is not part of the grammar and is rejected.

Example:
    @validate_call
    def process(value: str_semver): ...
"""
