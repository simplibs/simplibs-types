from typing import Any
from typing import Annotated
from simplibs.rules import in_range
from simplibs.rules import is_finite


def float_in_range(min_val: float, max_val: float) -> Any:
    """Validated type for a float within a given inclusive range.

    Init Params:
        min_val (float): The inclusive lower bound.
        max_val (float): The inclusive upper bound.

    Validation pipeline:
        1. Value must be of type `float`.
        2. Value must lie within the inclusive range [`min_val`, `max_val`].
        3. Value must be finite (an infinite bound would otherwise let infinity through).

    Detailed description:
        A `NaN` value is refused by the range check, and a `NaN` bound is
        refused when the type is built.

    Example:
        UnitRange = float_in_range(0.0, 1.0)

        @validate_call
        def process(value: UnitRange): ...
    """
    return Annotated[float, in_range(min_val, max_val) & is_finite]