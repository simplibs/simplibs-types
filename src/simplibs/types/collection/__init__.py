_DESIGN_NOTES = """
# Collection Package

## Purpose
Validated types for the four built-in container types. Each sub-package
groups one container's types (non-emptiness, length constraints, item
uniqueness, per-item validation via the `*_of` factories).

## Internal Components Registry

| Component | Type        | Description                                                             |
| :-------- | :---------- | :---------------------------------------------------------------------- |
| `dict`    | Sub-Package | Types for `dict` (emptiness, length, `dict_keys_of`, `dict_values_of`). |
| `list`    | Sub-Package | Types for `list` (emptiness, uniqueness, length, `list_of`).            |
| `set`     | Sub-Package | Types for `set` (emptiness, length, `set_of`).                          |
| `tuple`   | Sub-Package | Types for `tuple` (emptiness, length, `tuple_of`).                      |
"""
