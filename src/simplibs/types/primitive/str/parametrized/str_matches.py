from typing import Any
from typing import Annotated
from simplibs.rules import regex


def str_matches(pattern: str, full_match: bool = False) -> Any:
    """Validated type for a string in which a given regular expression
    finds a match.

    Init Params:
        pattern (str): The regular expression the value must match.
        full_match (bool): Require the pattern to cover the whole value.
            Defaults to False.

    Validation pipeline:
        1. Value must be of type `str`.
        2. `pattern` must be found in the value, or cover all of it when
           `full_match` is True.

    Detailed description:
        By default the pattern is searched anywhere in the value:
        `str_matches(r"[0-9]+")` also accepts `"abc123"`. With
        `full_match=True` the whole value has to match, so the pattern needs
        no anchors.

    Example:
        DigitsOnly = str_matches(r"[0-9]+", full_match=True)

        @validate_call
        def process(value: DigitsOnly): ...
    """
    return Annotated[str, regex(pattern, full_match=full_match)]