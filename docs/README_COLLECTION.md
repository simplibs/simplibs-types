# 🧺 `types/collection` — Collection types

Types for `dict`, `list`, `set` and `tuple`: whether they are empty, how many items they hold, whether the items are unique, and a rule that every item (or every key, or every value) must satisfy.

```python
from simplibs.types import list_not_empty, list_of, dict_values_of
```

## A note on the rule for items

`list_of`, `set_of`, `tuple_of`, `dict_keys_of` and `dict_values_of` take a **rule** (from `simplibs-rules`), a **plain type** (`int`) or **another validated type** (`int_positive`). A bare function such as a `lambda` is refused at once with a `ParamError`; wrap it in `user_rule(...)` first.

## A note on the exact type

Each family takes exactly its own container: a `tuple` is not a `list`, and a `frozenset` is not a `set`. `tuple_of` checks every item with the same rule, so it is for a tuple of equal items, not for a tuple with a fixed shape.

---

## 🧭 Table of Contents

* [dict](#dict)
* [list](#list)
* [set](#set)
* [tuple](#tuple)
* [Quick reference — all 27](#quick-reference--all-27)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../README.md#-collection--containers)

---

### dict

Dictionaries: emptiness, number of items, and rules for keys and values. 7 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `dict_not_empty` | A non-empty dictionary. | `{"a": 1}`, `{"key": "value", "number": 42}`, `{1: True}` | `{}` |

| Factory | Description | Example | Accepts | Rejects |
|---------|-------------|---------|---------|---------|
| `dict_length(exact: int)` | A dictionary with an exact number of items. | `dict_length(2)` | `{"a": 1, "b": 2}`, `{1: "x", 2: "y"}` | `{}`, `{"a": 1}`, `{"a": 1, "b": 2, "c": 3}` |
| `dict_min_length(min_length: int)` | A dictionary with a minimum number of items. | `dict_min_length(2)` | `{"a": 1, "b": 2}`, `{"a": 1, "b": 2, "c": 3}` | `{}`, `{"a": 1}` |
| `dict_max_length(max_length: int)` | A dictionary with a maximum number of items. | `dict_max_length(2)` | `{}`, `{"a": 1}`, `{"a": 1, "b": 2}` | `{"a": 1, "b": 2, "c": 3}` |
| `dict_length_range(min_length: int, max_length: int)` | A dictionary whose number of key-value pairs falls within a given inclusive range. | `dict_length_range(1, 3)` | `{"a": 1}`, `{"a": 1, "b": 2}`, `{"a": 1, "b": 2, "c": 3}` | `{}`, `{"a": 1, "b": 2, "c": 3, "d": 4}` |
| `dict_keys_of(key_rule)` | A dictionary whose every key satisfies a given rule. | `dict_keys_of(greater_than(0))` | `{}`, `{1: "a"}`, `{1: "a", 2: "b"}` | `{0: "a"}`, `{-1: "a"}`, `{1: "a", -2: "b"}` |
| `dict_values_of(value_rule)` | A dictionary whose every value satisfies a given rule. | `dict_values_of(greater_than(0))` | `{}`, `{"a": 1}`, `{"a": 1, "b": 5}` | `{"a": 0}`, `{"a": -1}`, `{"a": 1, "b": -2}` |

**Example usage:**
```python
from simplibs.types import int_percentage, dict_values_of
from simplibs.validate import validate_call

Grades = dict_values_of(int_percentage)

@validate_call
def record(grades: Grades) -> None: ...

record({"math": 90, "art": 75})    # fine
record({"math": 190})              # raises ValidationError: a value above 100
```

[▲ Back to top](#-table-of-contents)

---

### list

Lists: emptiness, uniqueness, number of items, and a rule for the items. 8 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `list_not_empty` | A non-empty list. | `[1]`, `["a", "b"]`, `[True, False, None]` | `[]` |
| `list_unique` | A list whose items are all unique. | `[]`, `[1, 2, 3]`, `["a", "b", "c"]` | `[1, 1]`, `["a", "b", "a"]`, `[True, True]` |
| `list_unique_not_empty` | A non-empty list whose items are all unique. | `[1]`, `[1, 2, 3]`, `["a", "b", "c"]` | `[]`, `[1, 1]` |

| Factory | Description | Example | Accepts | Rejects |
|---------|-------------|---------|---------|---------|
| `list_length(exact: int)` | A list with an exact number of items. | `list_length(2)` | `[1, 2]`, `["a", "b"]` | `[]`, `[1]`, `[1, 2, 3]` |
| `list_min_length(min_length: int)` | A list with a minimum number of items. | `list_min_length(2)` | `[1, 2]`, `[1, 2, 3]` | `[]`, `[1]` |
| `list_max_length(max_length: int)` | A list with a maximum number of items. | `list_max_length(2)` | `[]`, `[1]`, `[1, 2]` | `[1, 2, 3]` |
| `list_length_range(min_length: int, max_length: int)` | A list whose number of items falls within a given inclusive range. | `list_length_range(1, 3)` | `[1]`, `[1, 2]`, `[1, 2, 3]` | `[]`, `[1, 2, 3, 4]` |
| `list_of(item_rule)` | A list whose every item satisfies a given rule. | `list_of(greater_than(0))` | `[]`, `[1]`, `[1, 2, 100]` | `[0]`, `[-1, 2, 3]`, `[1, 2, -5]` |

**Example usage:**
```python
from simplibs.types import str_slug, list_of
from simplibs.validate import validate_call

Tags = list_of(str_slug)

@validate_call
def tag(tags: Tags) -> None: ...

tag(["news", "python"])    # fine
tag(["news", "Not A Slug"])    # raises ValidationError: an item is not a slug
```

[▲ Back to top](#-table-of-contents)

---

### set

Sets: emptiness, number of items, and a rule for the items. 6 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `set_not_empty` | A non-empty set. | `{1}`, `{"a", "b"}`, `{True, False}` | `set()` |

| Factory | Description | Example | Accepts | Rejects |
|---------|-------------|---------|---------|---------|
| `set_length(exact: int)` | A set with an exact number of items. | `set_length(2)` | `{1, 2}`, `{"a", "b"}` | `set()`, `{1}`, `{1, 2, 3}` |
| `set_min_length(min_length: int)` | A set with a minimum number of items. | `set_min_length(2)` | `{1, 2}`, `{1, 2, 3}` | `set()`, `{1}` |
| `set_max_length(max_length: int)` | A set with a maximum number of items. | `set_max_length(2)` | `set()`, `{1}`, `{1, 2}` | `{1, 2, 3}` |
| `set_length_range(min_length: int, max_length: int)` | A set whose number of items falls within a given inclusive range. | `set_length_range(1, 3)` | `{1}`, `{1, 2}`, `{1, 2, 3}` | `set()`, `{1, 2, 3, 4}` |
| `set_of(item_rule)` | A set whose every item satisfies a given rule. | `set_of(greater_than(0))` | `set()`, `{1}`, `{1, 2, 100}` | `{0}`, `{-1, 2, 3}`, `{1, 2, -5}` |

**Example usage:**
```python
from simplibs.types import int_positive, set_of
from simplibs.validate import validate_call

Ids = set_of(int_positive)

@validate_call
def select(ids: Ids) -> None: ...

select({1, 2, 3})    # fine
select({1, -2})      # raises ValidationError: an item is not positive
```

[▲ Back to top](#-table-of-contents)

---

### tuple

Tuples: emptiness, number of items, and a rule for the items. 6 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `tuple_not_empty` | A non-empty tuple. | `(1,)`, `("a", "b")`, `(True, False, None)` | `()` |

| Factory | Description | Example | Accepts | Rejects |
|---------|-------------|---------|---------|---------|
| `tuple_length(exact: int)` | A tuple with an exact number of items. | `tuple_length(2)` | `(1, 2)`, `("a", "b")` | `()`, `(1,)`, `(1, 2, 3)` |
| `tuple_min_length(min_length: int)` | A tuple with a minimum number of items. | `tuple_min_length(2)` | `(1, 2)`, `(1, 2, 3)` | `()`, `(1,)` |
| `tuple_max_length(max_length: int)` | A tuple with a maximum number of items. | `tuple_max_length(2)` | `()`, `(1,)`, `(1, 2)` | `(1, 2, 3)` |
| `tuple_length_range(min_length: int, max_length: int)` | A tuple whose number of items falls within a given inclusive range. | `tuple_length_range(1, 3)` | `(1,)`, `(1, 2)`, `(1, 2, 3)` | `()`, `(1, 2, 3, 4)` |
| `tuple_of(item_rule)` | A tuple whose every item satisfies a given rule. | `tuple_of(greater_than(0))` | `()`, `(1,)`, `(1, 2, 100)` | `(0,)`, `(-1, 2, 3)`, `(1, 2, -5)` |

**Example usage:**
```python
from simplibs.types import tuple_length_range
from simplibs.validate import validate_call

Pair = tuple_length_range(2, 2)

@validate_call
def move(by: Pair) -> None: ...

move((3, 4))       # fine
move((3, 4, 5))    # raises ValidationError: more than two items
```

[▲ Back to top](#-table-of-contents)

---

### Quick reference — all 27

| Group | Count | Types |
|-------|-------|-------|
| dict | 7 | `dict_not_empty` `dict_length` `dict_min_length` `dict_max_length` `dict_length_range` `dict_keys_of` `dict_values_of` |
| list | 8 | `list_not_empty` `list_unique` `list_unique_not_empty` `list_length` `list_min_length` `list_max_length` `list_length_range` `list_of` |
| set | 6 | `set_not_empty` `set_length` `set_min_length` `set_max_length` `set_length_range` `set_of` |
| tuple | 6 | `tuple_not_empty` `tuple_length` `tuple_min_length` `tuple_max_length` `tuple_length_range` `tuple_of` |
| **Total** | **27** | |

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

This package raises no errors of its own. A bad argument to a factory (`list_length_range(3, 1)`) is reported by `simplibs-rules` with its own `RULES_…` error name. A value that does not fit a type is reported by the validator that checks the annotation (`validate_call` raises a `ValidationError`).

[⬅️ Back to main README](../README.md#-collection--containers)
