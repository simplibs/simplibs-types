# Direct:
from .direct.dict_not_empty import dict_not_empty
# Parametric:
from .parametrized.dict_length import dict_length
from .parametrized.dict_min_length import dict_min_length
from .parametrized.dict_max_length import dict_max_length
from .parametrized.dict_length_range import dict_length_range
from .parametrized.dict_keys_of import dict_keys_of
from .parametrized.dict_values_of import dict_values_of


_DESIGN_NOTES = """
# Dict Sub-Package

## Purpose
Validated types for `dict` — non-emptiness, length constraints (exact, minimum,
maximum, range of key-value pairs), and per-key / per-value validation
via `dict_keys_of` and `dict_values_of`.

## Internal Components Registry

| Component           | Type           | Description                                              |
| :------------------ | :------------- | :------------------------------------------------------- |
| `direct`            | Sub-Package    | Ready-made validated types without parameters.           |
| `parametrized`      | Sub-Package    | Factories that build a validated type from parameters.   |
| `dict_not_empty`    | Validated Type | Non-empty dictionary.                                    |
| `dict_length`       | Factory        | Dictionary with an exact number of items.                |
| `dict_min_length`   | Factory        | Dictionary with a minimum number of items.               |
| `dict_max_length`   | Factory        | Dictionary with a maximum number of items.               |
| `dict_length_range` | Factory        | Dictionary with a number of items in an inclusive range. |
| `dict_keys_of`      | Factory        | Dictionary whose every key satisfies a given rule.       |
| `dict_values_of`    | Factory        | Dictionary whose every value satisfies a given rule.     |
"""