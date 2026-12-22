import importlib
from pathlib import Path

import pytest

PACKAGE_NAME = "types"  # the part after `simplibs.`, filled in by the generator

package = importlib.import_module(f"simplibs.{PACKAGE_NAME}")

# The public names, written out by hand and grouped by what they are. Adding or removing one is a decision.
EXPECTED: set[str] = {
    # dict
    "dict_not_empty", "dict_length", "dict_min_length", "dict_max_length", "dict_length_range",
    "dict_keys_of", "dict_values_of",
    # list
    "list_not_empty", "list_unique", "list_unique_not_empty", "list_of", "list_length", "list_min_length",
    "list_max_length", "list_length_range",
    # set
    "set_not_empty", "set_of", "set_length", "set_min_length", "set_max_length", "set_length_range",
    # tuple
    "tuple_not_empty", "tuple_of", "tuple_length", "tuple_min_length", "tuple_max_length",
    "tuple_length_range",
    # bool
    "bool_true", "bool_false",
    # bytes
    "bytes_empty", "bytes_not_empty", "bytes_length", "bytes_min_length", "bytes_max_length",
    "bytes_length_range",
    # float
    "float_positive", "float_negative", "float_non_negative", "float_non_positive", "float_zero",
    "float_not_zero", "float_finite", "float_not_nan", "float_not_infinite", "float_probability",
    "float_percentage", "float_latitude", "float_longitude", "float_gt", "float_ge", "float_lt", "float_le",
    "float_in_range",
    # int | float
    "int_float_positive", "int_float_negative", "int_float_non_negative", "int_float_non_positive",
    "int_float_zero", "int_float_not_zero", "int_float_finite", "int_float_in_range",
    # int
    "int_positive", "int_negative", "int_non_negative", "int_non_positive", "int_zero", "int_not_zero",
    "int_even", "int_odd", "int_positive_even", "int_positive_odd", "int_non_negative_even", "int_uint8",
    "int_int8", "int_int16", "int_uint16", "int_int32", "int_uint32", "int_int64", "int_uint64",
    "int_percentage", "int_port", "int_year", "int_month", "int_day_of_month", "int_hour", "int_minute",
    "int_second", "int_gt", "int_ge", "int_lt", "int_le", "int_eq", "int_ne", "int_in_range",
    "int_divisible_by", "int_one_of",
    # str
    "str_empty", "str_not_empty", "str_blank", "str_not_blank", "str_whitespace", "str_alpha", "str_alnum",
    "str_digit", "str_ascii", "str_printable", "str_lower", "str_upper", "str_title", "str_no_whitespace",
    "str_single_line", "str_identifier", "str_slug", "str_snake_case", "str_camel_case", "str_pascal_case",
    "str_upper_snake_case", "str_email", "str_url", "str_uuid", "str_hex_color", "str_hex", "str_hostname",
    "str_phone_e164", "str_semver", "str_iso_date", "str_length", "str_min_length", "str_max_length",
    "str_length_range", "str_starts_with", "str_ends_with", "str_contains", "str_matches", "str_one_of",
}

# The sub-packages of the root: besides the public names the package shows only these.
SUBPACKAGES: set[str] = {"collection", "primitive"}

# Fill in to check that the names are of the right kind (callable, class).
CALLABLES: tuple[str, ...] = (
    "bytes_length", "bytes_length_range", "bytes_max_length",
    "bytes_min_length", "dict_keys_of", "dict_length",
    "dict_length_range", "dict_max_length", "dict_min_length",
    "dict_values_of", "float_ge", "float_gt",
    "float_in_range", "float_le", "float_lt",
    "int_divisible_by", "int_eq", "int_float_in_range",
    "int_ge", "int_gt", "int_in_range",
    "int_le", "int_lt", "int_ne",
    "int_one_of", "list_length", "list_length_range",
    "list_max_length", "list_min_length", "list_of",
    "set_length", "set_length_range", "set_max_length",
    "set_min_length", "set_of", "str_contains",
    "str_ends_with", "str_length", "str_length_range",
    "str_matches", "str_max_length", "str_min_length",
    "str_one_of", "str_starts_with", "tuple_length",
    "tuple_length_range", "tuple_max_length", "tuple_min_length",
    "tuple_of",
)
CLASSES: tuple[str, ...] = ()

# The sub-packages that have an `__all__` of their own, written out by hand (leave it empty if none has one).
DOMAINS: dict[str, set[str]] = {}  # e.g. {"actions": {"ActionA", "ActionB"}}

# The names of the root that are the very objects of a sub-package: the name and the sub-package it comes from.
ORIGINS: dict[str, str] = {}  # e.g. {"function_a": "logic", "register_all": "plugin"}


def test_the_public_names_are_exactly_the_agreed_ones() -> None:
    assert set(package.__all__) == EXPECTED


def test_no_name_is_listed_twice() -> None:
    assert len(package.__all__) == len(set(package.__all__))


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_every_public_name_exists(name: str) -> None:
    assert hasattr(package, name)


def test_a_star_import_brings_exactly_the_public_names() -> None:
    namespace: dict = {}
    exec(f"from simplibs.{PACKAGE_NAME} import *", namespace)
    namespace.pop("__builtins__")
    assert set(namespace) == EXPECTED


def test_nothing_else_is_public() -> None:
    # Besides the public names, the package shows only its own sub-packages.
    public = {name for name in dir(package) if not name.startswith("_")}
    assert public - set(package.__all__) <= SUBPACKAGES


@pytest.mark.parametrize("name", CALLABLES)
def test_the_functions_are_callable(name: str) -> None:
    assert callable(getattr(package, name))


@pytest.mark.parametrize("name", CLASSES)
def test_the_classes_are_classes(name: str) -> None:
    assert isinstance(getattr(package, name), type)


@pytest.mark.parametrize("domain", sorted(DOMAINS))
def test_a_sub_package_lists_exactly_its_agreed_names(domain: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{domain}")
    assert set(module.__all__) == DOMAINS[domain]
    assert len(module.__all__) == len(set(module.__all__))
    assert all(hasattr(module, name) for name in module.__all__)


@pytest.mark.parametrize(("name", "origin"), sorted(ORIGINS.items()))
def test_a_root_name_is_the_very_object_of_its_sub_package(name: str, origin: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{origin}")
    assert getattr(package, name) is getattr(module, name), name


def test_the_package_is_marked_as_typed() -> None:
    assert (Path(package.__file__).parent / "py.typed").is_file()


# Add here, only where the library has them:
#   - the documented values of the root's constants
#   - names that must NOT be in the root (kept in a sub-package), asserted absent
#   - `__main__.py` exists, if the package can be run as a module
