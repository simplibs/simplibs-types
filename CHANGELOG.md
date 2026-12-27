# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

---

## [1.1.0] - 2026-12-27

### ✨ Added

* `str_matches(pattern, full_match=False)` — with `full_match=True` the pattern has to cover the whole value

### 🔄 Changed

* A `NaN` value given to `float_percentage`, `float_probability`, `float_latitude`, `float_longitude`, `float_in_range` or `int_float_in_range` is now reported as `RULES_IN_RANGE_ERROR` (it was `RULES_IS_FINITE_ERROR`). The value is refused as before
* A `NaN` bound or limit given to a range or comparison factory, such as `float_in_range(float("nan"), 10.0)`, is now refused with `RULES_NAN_BOUND_ERROR`
* The format types of `str` match the whole string through `full_match=True` instead of anchors. They accept the same values; only the description in the error message differs
* Dependencies raised to `simplibs-rules>=1.2.0` and `simplibs-exception>=1.5.0` (development: `simplibs-validate>=1.2.1`)

---

## [1.0.0] - 2026-12-22

### ✨ Added

#### `primitive/int`

* `int_int16`, `int_uint16`, `int_int32`, `int_uint32`, `int_int64`, `int_uint64` — integers in the signed and unsigned 16-, 32- and 64-bit ranges, next to `int_int8` and `int_uint8`
* `int_one_of(*options)` — an integer restricted to a fixed set of allowed values

#### `primitive/str`

* `str_camel_case`, `str_pascal_case`, `str_upper_snake_case` — naming styles next to `str_snake_case`
* `str_hex`, `str_hostname`, `str_phone_e164`, `str_semver`, `str_iso_date` — strings of hexadecimal digits, hostnames, E.164 phone numbers, semantic versions and ISO 8601 dates (shape only)

#### `collection`

* `list_length_range(min_length, max_length)`, `tuple_length_range(...)`, `set_length_range(...)`, `dict_length_range(...)` — a number of items in an inclusive range
* `dict_keys_of(key_rule)`, `dict_values_of(value_rule)` — a dictionary whose every key, or every value, satisfies a rule

#### Exceptions

* `TYPES_ONE_OF_REQUIRES_OPTIONS_ERROR` — a `ParamError` (wrapping `ValueError`) raised by `str_one_of()` and `int_one_of()` when called without a single allowed value

#### Documentation

* Main `README.md` rewritten in the form of the guide, with the notes on type checkers and the migration note
* Helper READMEs in `docs/` (renamed from `README_TYPES_*.md`): `README_BOOL.md`, `README_BYTES.md`, `README_COLLECTION.md`, `README_FLOAT.md`, `README_INT.md`, `README_INT_FLOAT.md` and `README_STR.md`; every type is covered, and the `int_float_*` family has a reference of its own for the first time

#### Tests & CI

* `tests/test_architecture.py` and `tests/test_public_api.py` — the folder structure and the 136 public names are checked
* Tests of every integer type for `True` and `False`, of every `float` type for `True`, of both `bool` types for `1` and `0`, and of the range types for `NaN`

#### Dependencies

* `simplibs-rules` — the rules every type is built from
* `simplibs-exception` — the structured error card of `str_one_of` and `int_one_of`

### 🔄 Changed

* The integer types (`int_*`) and the `int_float_*` types refuse `True` and `False`: a `bool` is no longer accepted as a number
* `list_of`, `set_of` and `tuple_of` take a rule, a plain type or another validated type; a bare `lambda` is refused at once with a `ParamError`
* `str_one_of()` and `int_one_of()` called without an option raise an error instead of returning a type that accepts nothing
* The internal folders were renamed (`primitives` → `primitive`, `collections` → `collection`); imports from `simplibs.types` are not affected
* `float_percentage`, `float_probability`, `float_latitude`, `float_longitude`, `float_in_range` and `int_float_in_range` refuse `NaN`

### 🐛 Fixed

* `list_of`, `set_of` and `tuple_of` did not apply a validated type given as the item rule (`list_of(int_positive)` accepted `[-1]`); every item is now checked
* `str_email`, `str_url`, `str_uuid`, `str_slug`, `str_snake_case`, `str_hex_color`, `str_single_line` and `str_no_whitespace` accepted a trailing newline (`"a@b.cz\n"`)
* The range types listed above accepted `NaN`
* `py.typed` is declared in `package-data`, so it is part of the built wheel
* The README advised wrapping a factory in `Annotated` again, which switched the validation off; it now shows the `TYPE_CHECKING` pattern

### 🗑️ Removed

* `int_multiple_of` — an alias of `int_divisible_by`

### 📋 Improved

* `str_matches` documents its search semantics and how to anchor a pattern (`\A`, `\Z`)
* `LICENSE` carries the year of the first release (2026)

---

## [0.2.0] - 2026-09-25

### 🔄 Changed

#### Refactoring type definitions to standard `Annotated`

* **Native Static Typing**: All parameterless preset types were refactored
  from `validated_type(...)` calls to native `typing.Annotated[...]` constructs.
  IDEs and static type checkers (PyCharm, Mypy, Pyright) now natively recognize
  these aliases as valid types for autocomplete and type hinting without warnings.
* **Redundant Type Validation Removal**: Simplified metadata rules in `Annotated`
  definitions. The validation engine (`simplibs-validate`) automatically
  inspects the target type argument of `Annotated[T, ...]` and prepends an
  implicit `IsInstance(T)` check. Consequently, metadata rules no longer need
  to re-verify the underlying base type, avoiding duplicate checks.

#### Dependencies

* **Lightweight Production Runtime**: Removed `simplibs-validate` and
  `simplibs-exception` from runtime dependencies. The core library now strictly
  depends only on `simplibs-rules`, drastically reducing package weight and
  footprint.
* `simplibs-validate` has been moved to `dev` dependencies solely to support
  the test suite (`pytest`).

### 📋 Improved

#### Parameterized Types Usage & Hints

* Parameterized type factories (functions returning `Annotated[T, ...]`) now
  use standard `Annotated` return types.
* *Note on Type Checker Behavior*: Assigning the return value of a function to
  a variable (e.g., `Triplet = tuple_length(3)`) and using it directly as a
  type annotation in signature definitions can trigger static type analyzer
  warnings (`Invalid type annotation`).
  * To circumvent this in user projects, you can either suppress the warning
    via `# type: ignore[valid-type]`, use the function call directly inside
    the annotation `@validate_call def process(x: tuple_length(3)): ...`, or
    wrap it into a secondary native `Annotated` alias (e.g., `Triplet =
    Annotated[tuple, has_length(3)]`).
  * The `simplibs-validate` engine seamlessly unrolls and resolves nested
    `Annotated` metadata structures at runtime.

---

## [0.1.0] - 2026-09-24

### ✨ Added

#### Preset Types — Collections (`simplibs.types.presets.collections`)

* `dict`: `dict_not_empty`, `dict_length`, `dict_min_length`, `dict_max_length`
* `list`: `list_not_empty`, `list_unique`, `list_unique_not_empty`, `list_of`,
  `list_length`, `list_min_length`, `list_max_length`
* `set`: `set_not_empty`, `set_of`, `set_length`, `set_min_length`, `set_max_length`
* `tuple`: `tuple_not_empty`, `tuple_of`, `tuple_length`, `tuple_min_length`,
  `tuple_max_length`
* `*_of` factories apply a given item rule to every element via `for_each`, and accept
  another validated type as a nested annotation

#### Preset Types — Numeric (`simplibs.types.presets.numeric`)

* `int`: sign/zero (`int_positive`, `int_negative`, `int_non_negative`,
  `int_non_positive`, `int_zero`, `int_not_zero`), parity (`int_even`, `int_odd`,
  `int_positive_even`, `int_positive_odd`, `int_non_negative_even`), bounded ranges
  (`int_uint8`, `int_int8`, `int_percentage`, `int_port`, `int_year`, `int_month`,
  `int_day_of_month`, `int_hour`, `int_minute`, `int_second`), and parameterized
  comparisons/equality/divisibility (`int_gt`, `int_ge`, `int_lt`, `int_le`, `int_eq`,
  `int_ne`, `int_in_range`, `int_divisible_by`, `int_multiple_of`)
* `float`: sign/zero, special IEEE-754 states (`float_finite`, `float_not_nan`,
  `float_not_infinite`), bounded ranges (`float_probability`, `float_percentage`,
  `float_latitude`, `float_longitude`), and parameterized comparisons/range
  (`float_gt`, `float_ge`, `float_lt`, `float_le`, `float_in_range`)
* `int | float` union: `number_positive`, `number_negative`, `number_non_negative`,
  `number_non_positive`, `number_zero`, `number_not_zero`, `number_finite`,
  `number_in_range`

#### Preset Types — Boolean (`simplibs.types.presets.bool`)

* `bool_true`, `bool_false`

#### Preset Types — String (`simplibs.types.presets.string`)

* Emptiness/blankness: `str_empty`, `str_not_empty`, `str_blank`, `str_not_blank`,
  `str_whitespace`
* Character classes & casing: `str_alpha`, `str_alnum`, `str_digit`, `str_ascii`,
  `str_printable`, `str_lower`, `str_upper`, `str_title`
* Shape: `str_no_whitespace`, `str_single_line`, `str_identifier`, `str_slug`,
  `str_snake_case`, `str_email`, `str_url`, `str_uuid`, `str_hex_color`
* Length: `str_length`, `str_min_length`, `str_max_length`, `str_length_range`
* Content: `str_starts_with`, `str_ends_with`, `str_contains`, `str_matches`,
  `str_one_of`

#### Preset Types — Bytes (`simplibs.types.presets.bytes`)

* `bytes_empty`, `bytes_not_empty`, `bytes_length`, `bytes_min_length`,
  `bytes_max_length`, `bytes_length_range`

#### Documentation

* Every preset — parameterless constant or parameterized factory alike — ships its own
  docstring (validation pipeline + usage example), so types stay self-explanatory on
  hover without needing to open external documentation
* Full reference documentation per category (collections, numeric, bool, string,
  bytes)
* Main README with the full preset catalog

#### Dependencies

* `simplibs-rules` — every predicate (`is_integer`, `greater_than`, `contains`, ...)
  and the `Rule` base class that presets in this library are composed from
* `simplibs-validate` — underlying validation engine and `validated_type` constructor

---

## Legend

* 🔄 **Changed** — modifications to existing functionality
* ✨ **Added** — new features and components
* 🐛 **Fixed** — bug fixes
* 📋 **Improved** — enhancements to existing features
* ⚠️ **Deprecated** — deprecated functionality (not used yet in this project)
* 🗑️ **Removed** — removed functionality (not used yet in this project)
