from typing import Any
from typing import Annotated
from simplibs.rules import has_length


def tuple_length_range(min_length: int, max_length: int) -> Any:
    """Validated type for a tuple whose number of items falls within a given
    inclusive range.

    Init Params:
        min_length (int): The inclusive minimum number of items.
        max_length (int): The inclusive maximum number of items.

    Validation pipeline:
        1. Value must be of type `tuple`.
        2. Value's length must lie within the inclusive range
           [`min_length`, `max_length`].

    Example:
        ShortTuple = tuple_length_range(1, 5)

        @validate_call
        def process(items: ShortTuple): ...
    """
    return Annotated[tuple, has_length(min_length=min_length, max_length=max_length)]
