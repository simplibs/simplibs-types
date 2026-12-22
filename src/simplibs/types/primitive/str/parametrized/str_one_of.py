from typing import Any
from typing import Annotated
from simplibs.rules import is_in
# Inners
from ..._validations import raise_one_of_requires_options_error


def str_one_of(*options: str) -> Any:
    """Validated type for a string restricted to a fixed set of allowed
    values.

    Init Params:
        *options (str): The set of values the string is allowed to equal.

    Validation pipeline:
        1. Value must be of type `str`.
        2. Value must equal one of `options`.

    Detailed description:
        Called without any option it raises a `ParamError` (also catchable as
        `ValueError`), because such a type could never accept a value.

    Example:
        Status = str_one_of("pending", "active", "closed")

        @validate_call
        def process(value: Status): ...
    """
    if not options:
        raise_one_of_requires_options_error("str_one_of", '"pending", "active"')
    return Annotated[str, is_in(options)]
