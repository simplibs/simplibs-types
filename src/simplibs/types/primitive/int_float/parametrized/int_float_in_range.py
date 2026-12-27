from typing import Any
from typing import Annotated
from simplibs.rules import in_range
from simplibs.rules import is_finite
from simplibs.rules import is_primitive_number


def int_float_in_range(min_val: Any, max_val: Any) -> Any:
    """Validated type for a number (int or float) within a given inclusive
    range.

    Init Params:
        min_val (Any): The inclusive lower bound.
        max_val (Any): The inclusive upper bound.

    Validation pipeline:
        1. Value must be of type `int` or `float` (a `bool` is not accepted).
        2. Value must lie within the inclusive range [`min_val`, `max_val`].
        3. Value must be finite (an infinite bound would otherwise let infinity through).

    Detailed description:
        A `NaN` value is refused by the range check, and a `NaN` bound is
        refused when the type is built.

    Example:
        ScoreRange = int_float_in_range(0, 100)

        @validate_call
        def process(value: ScoreRange): ...
    """
    return Annotated[int | float, is_primitive_number & in_range(min_val, max_val) & is_finite]