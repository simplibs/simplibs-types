from typing import Any
from typing import Annotated
from simplibs.rules import regex


def str_matches(pattern: str) -> Any:
    """Validated type for a string in which a given regular expression
    finds a match.

    Init Params:
        pattern (str): The regular expression the value must match.

    Validation pipeline:
        1. Value must be of type `str`.
        2. `pattern` must be found in the value (search semantics).

    Detailed description:
        The pattern is searched anywhere in the value, it does not have to
        cover all of it: `str_matches(r"[0-9]+")` also accepts `"abc123"`.
        To require a full match, anchor the pattern with `\\A` and `\\Z`.
        Prefer `\\Z` over `$`, because `$` also matches just before a
        trailing newline.

    Example:
        DigitsOnly = str_matches(r"\\A[0-9]+\\Z")

        @validate_call
        def process(value: DigitsOnly): ...
    """
    return Annotated[str, regex(pattern)]