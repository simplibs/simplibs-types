_DESIGN_NOTES = """
# Primitive Package

## Purpose
Validated types for Python's built-in scalar types. Each sub-package
groups the types of one scalar type (sign, zero, ranges, patterns, and
other type-specific constraints).

## Internal Components Registry

| Component      | Type        | Description                                                                |
| :------------- | :---------- | :------------------------------------------------------------------------- |
| `bool`         | Sub-Package | Types for `bool` (fixed truthy/falsy values).                              |
| `bytes`        | Sub-Package | Types for `bytes` (emptiness, length).                                     |
| `float`        | Sub-Package | Types for `float` (sign, zero, NaN/infinity, ranges).                      |
| `int`          | Sub-Package | Types for `int` (sign, zero, parity, ranges, divisibility, values).        |
| `int_float`    | Sub-Package | Types for the union of `int` and `float` (sign, zero, finiteness, ranges). |
| `str`          | Sub-Package | Types for `str` (emptiness, character classes, patterns).                  |
| `_validations` | Folder      | Internal validations shared by several families; not exported.             |
"""
