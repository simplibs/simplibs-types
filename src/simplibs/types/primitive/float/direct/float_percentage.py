from typing import Annotated
from simplibs.rules import in_range
from simplibs.rules import is_finite


float_percentage = Annotated[float, in_range(0.0, 100.0) & is_finite]
"""Validated type for a float representing a percentage.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `float`.
    2. Value must lie within the inclusive range [0.0, 100.0].
    3. Value must be finite (NaN is rejected — a comparison with NaN is never out of range).

Example:
    @validate_call
    def process(value: float_percentage): ...
"""