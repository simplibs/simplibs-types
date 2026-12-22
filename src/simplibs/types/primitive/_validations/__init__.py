from .raise_one_of_requires_options_error import raise_one_of_requires_options_error


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
Internal validations shared by several families of the `primitive` package (here: the `*_one_of` factories of
`str` and `int`). Not exported by the library.

## Internal Components Registry

| Component                             | Type     | Description                                                                |
| :------------------------------------ | :------- | :------------------------------------------------------------------------- |
| `raise_one_of_requires_options_error` | Function | Raises the error of a `*_one_of` factory called without any allowed value. |
"""
