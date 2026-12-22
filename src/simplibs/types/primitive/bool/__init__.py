# Direct:
from .direct.bool_true import bool_true
from .direct.bool_false import bool_false


_DESIGN_NOTES = """
# Bool Sub-Package

## Purpose
Validated types for `bool` — fixed truthy/falsy values.

## Internal Components Registry

| Component      | Type           | Description                                            |
| :------------- | :------------- | :----------------------------------------------------- |
| `direct`       | Sub-Package    | Ready-made validated types without parameters.         |
| `parametrized` | Sub-Package    | Factories that build a validated type from parameters. |
| `bool_true`    | Validated Type | Boolean that must be `True`.                           |
| `bool_false`   | Validated Type | Boolean that must be `False`.                          |
"""