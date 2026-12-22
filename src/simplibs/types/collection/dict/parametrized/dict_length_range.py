from typing import Any
from typing import Annotated
from simplibs.rules import has_length


def dict_length_range(min_length: int, max_length: int) -> Any:
    """Validated type for a dictionary whose number of key-value pairs falls within a given
    inclusive range.

    Init Params:
        min_length (int): The inclusive minimum number of key-value pairs.
        max_length (int): The inclusive maximum number of key-value pairs.

    Validation pipeline:
        1. Value must be of type `dict`.
        2. Value's length must lie within the inclusive range
           [`min_length`, `max_length`].

    Example:
        SmallDict = dict_length_range(1, 5)

        @validate_call
        def process(data: SmallDict): ...
    """
    return Annotated[dict, has_length(min_length=min_length, max_length=max_length)]
