from typing import Annotated
from simplibs.rules import in_range
from simplibs.rules import is_finite


float_longitude = Annotated[float, in_range(-180.0, 180.0) & is_finite]
"""Validated type for a float representing a geographic longitude.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `float`.
    2. Value must lie within the inclusive range [-180.0, 180.0].
    3. Value must be finite (NaN is rejected — a comparison with NaN is never out of range).

Example:
    @validate_call
    def process(value: float_longitude): ...
"""