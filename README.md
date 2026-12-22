# 🧩 `simplibs-types`

[![PyPI](https://img.shields.io/pypi/v/simplibs-types)](https://pypi.org/project/simplibs-types/)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/downloads/)
[![Licence](https://img.shields.io/badge/licence-MIT-green)](https://github.com/simplibs/simplibs-types/blob/main/LICENSE)
[![tests](https://github.com/simplibs/simplibs-types/actions/workflows/tests.yml/badge.svg)](https://github.com/simplibs/simplibs-types/actions)

**Ready-made validated types for the most common cases — `int_positive`, `str_email`, `list_of(...)` — built on `simplibs-rules`, with no logic of their own.**

A rule from [`simplibs-rules`](https://pypi.org/project/simplibs-rules/) answers one question: does this value satisfy me? `simplibs-types` gives the usual answers a name. Instead of writing `Annotated[int, is_integer & greater_than(0)]` at every call site, you write `int_positive`. The library is a catalog of 136 such definitions for numbers, strings, bytes and collections; each one is a plain `typing.Annotated`, and each carries its own docstring, so it explains itself on hover. The checking is done by whatever validates the annotation, for instance `validate_call` of `simplibs-validate`.

```python
from simplibs.types import int_positive, int_port, str_email
from simplibs.validate import validate_call

@validate_call
def connect(email: str_email, port: int_port, retries: int_positive) -> None: ...

connect("user@example.com", 8080, 3)     # fine
connect("user@example.com", True, 3)     # raises ValidationError: a bool is not a number
```

> The types are built from the rules of [`simplibs-rules`](https://pypi.org/project/simplibs-rules/) and enforced by a validator such as [`simplibs-validate`](https://pypi.org/project/simplibs-validate/) (`validate_call`, `validate_dataclass`). This library only gives the combinations a name.

---

## 🧭 The Core Philosophy

The usual way to constrain a value is to repeat an annotation at every call site, a little different each time, and to forget the traps on the way: `True` is an `int`, `NaN` is never outside a range, and `$` matches just before a trailing newline. `simplibs-types` takes those traps seriously:

* **A name instead of a repeated expression.** `int_port` says what it is, and one definition serves every call site.
* **No logic of its own.** Every type is a definition: an `Annotated` made of rules from `simplibs-rules`, or a factory that returns one. Nothing here checks anything; the validator does.
* **A type says what it refuses.** A `bool` is not a number, `NaN` is not in a range, a trailing newline is not part of an email. Each of these is a case in the tests, not a hope.
* **Layers that only look left.** `simplibs-exception` ← `simplibs-rules` ← `simplibs-types`: every layer imports only from those before it.

```python
from simplibs.types import int_port
from simplibs.validate import validate_call

@validate_call
def listen(port: int_port) -> None: ...

listen(8080)     # fine
listen(True)     # raises ValidationError: True is a bool, not an int
listen(70000)    # raises ValidationError: above 65535
```

---

## 📦 Installation

```bash
pip install simplibs-types
```

Requires Python 3.11+. Runtime dependencies (installed automatically): [`simplibs-rules`](https://pypi.org/project/simplibs-rules/) (the rules every type is built from); [`simplibs-exception`](https://pypi.org/project/simplibs-exception/) (the structured error card of `str_one_of` and `int_one_of`). To enforce the types you need a validator such as [`simplibs-validate`](https://pypi.org/project/simplibs-validate/), which is not a dependency.

> ⚠️ **Migration note (v0.2.0 → v1.0.0):** `int_multiple_of` was removed; use `int_divisible_by`. The integer types now refuse `True` and `False`. `list_of`, `set_of` and `tuple_of` refuse a bare `lambda` (wrap it in `user_rule`), and the string types that check a format no longer accept a trailing newline.

---

## 🚀 Quick Start in 60 Seconds

### Level 1: Use a ready-made type

```python
from simplibs.types import int_positive
from simplibs.validate import validate_call

@validate_call
def set_quantity(amount: int_positive) -> None: ...

set_quantity(3)     # fine
set_quantity(-1)    # raises ValidationError: not above zero
```

### Level 2: A type with a parameter

A factory takes the limits and returns a type. Name it once, use it everywhere:

```python
from simplibs.types import str_length_range, int_in_range
from simplibs.validate import validate_call

Username = str_length_range(3, 20)
Dice = int_in_range(1, 6)

@validate_call
def create_account(username: Username, lucky: Dice) -> None: ...

create_account("ada", 4)    # fine
create_account("ab", 4)     # raises ValidationError: the username is shorter than 3
```

### Level 3: A rule for every item

```python
from simplibs.types import int_percentage, str_slug, list_of, dict_values_of
from simplibs.validate import validate_call

Tags = list_of(str_slug)
Grades = dict_values_of(int_percentage)

@validate_call
def publish(tags: Tags, grades: Grades) -> None: ...

publish(["news", "python"], {"math": 90})    # fine
publish(["Not A Slug"], {"math": 90})        # raises ValidationError: an item is not a slug
```

### Level 4: A type of your own

A type of your own is a plain `Annotated` built from rules. Put the rules next to each other with `&`; never put one of the types of this library inside another `Annotated` (see [the note below](#-a-note-on-type-checkers)).

```python
from typing import Annotated
from simplibs.rules import in_range, is_integer
from simplibs.validate import validate_call

UserPort = Annotated[int, is_integer & in_range(1024, 65535)]

@validate_call
def open_port(port: UserPort) -> None: ...

open_port(8080)     # fine
open_port(80)       # raises ValidationError: below 1024
open_port(True)     # raises ValidationError: a bool is not an int
```

---

## 🛠️ Architecture & Package Structure

```
src/simplibs/types/
├── collection/     ◄── dict, list, set, tuple
└── primitive/      ◄── bool, bytes, float, int, int_float, str
```

The root of the package exports every type and every factory, flat. The folders are for the people who work on the library; a user imports from the root only, and never needs to know which folder a type lives in.

```python
from simplibs.types import int_positive, str_email        # ready-made types
from simplibs.types import int_in_range, list_of           # factories: they return a type
```

---

## 🧺 `collection/` — Containers

Types for the four built-in containers: whether they are empty, how many items they hold, whether the items are unique, and a rule for every item, key or value. Each family takes exactly its own container.

| Types | Count | What it covers | Reference |
|-------|-------|----------------|-----------|
| `dict_*`, `list_*`, `set_*`, `tuple_*` | 27 | emptiness, length, uniqueness, rules for items (`dict` 7, `list` 8, `set` 6, `tuple` 6) | [README_COLLECTION](https://github.com/simplibs/simplibs-types/blob/main/docs/README_COLLECTION.md) |

---

## 🧱 `primitive/` — Scalar types

Types for the built-in scalars. The integer types refuse `bool`, the range types refuse `NaN`, and the pattern types match the whole string.

| Types | Count | What it covers | Reference |
|-------|-------|----------------|-----------|
| `bool_*` | 2 | a `bool` with a fixed value | [README_BOOL](https://github.com/simplibs/simplibs-types/blob/main/docs/README_BOOL.md) |
| `bytes_*` | 6 | emptiness and length of `bytes` | [README_BYTES](https://github.com/simplibs/simplibs-types/blob/main/docs/README_BYTES.md) |
| `float_*` | 18 | sign, special values, everyday ranges, comparisons | [README_FLOAT](https://github.com/simplibs/simplibs-types/blob/main/docs/README_FLOAT.md) |
| `int_*` | 36 | sign, parity, bit widths, everyday ranges, comparisons, divisibility, fixed values | [README_INT](https://github.com/simplibs/simplibs-types/blob/main/docs/README_INT.md) |
| `int_float_*` | 8 | a value that may be an `int` or a `float`: sign, finiteness, range | [README_INT_FLOAT](https://github.com/simplibs/simplibs-types/blob/main/docs/README_INT_FLOAT.md) |
| `str_*` | 39 | emptiness, character classes, naming styles, formats, length, content | [README_STR](https://github.com/simplibs/simplibs-types/blob/main/docs/README_STR.md) |

---

## 🧰 A Note on Type Checkers

A type without parameters (`int_positive`, `str_email` …) is a plain `Annotated` alias, and every type checker reads it as the type it wraps. A factory is a function call, and a checker does not accept a call as an annotation: `mypy` reports `Variable "Username" is not valid as a type` for `Username = str_length_range(3, 20)`. This pattern satisfies the checker and keeps the validation (checked with `mypy`):

```python
from typing import TYPE_CHECKING
from simplibs.types import str_length_range

if TYPE_CHECKING:
    Username = str                          # what the type checker sees
else:
    Username = str_length_range(3, 20)      # what the validator sees
```

> ⚠️ Do not wrap the result of a factory in `Annotated` again (`Annotated[str, str_length_range(3, 20)]`). The checker is satisfied, but nothing is validated at run time.

---

## ⚠️ Exceptions

The library defines no exception classes of its own. Where it raises itself, it raises a structured card of [`simplibs.exception`](https://pypi.org/project/simplibs-exception/), and the error names start with `TYPES_`.

| Error name | Class | Wraps | Raised when |
|------------|-------|-------|-------------|
| `TYPES_ONE_OF_REQUIRES_OPTIONS_ERROR` | `ParamError` | `ValueError` | `str_one_of()` or `int_one_of()` is called without a single allowed value |

Everything else that can go wrong around a type is reported by the libraries below this one:

| Situation | How it is reported |
|-----------|--------------------|
| A value does not fit a type | The validator that checks the annotation raises its error (`validate_call` raises a `ValidationError`) |
| A bad argument to a factory, such as `int_in_range(10, 0)` | The card of `simplibs-rules`, with its own `RULES_…` name |
| A bare `lambda` as the rule of `list_of`, `set_of`, `tuple_of`, `dict_keys_of` or `dict_values_of` | The card of `simplibs-rules`; wrap the function in `user_rule(...)` |

Each helper README ends with the errors of its own package.

---

## 🔗 Related libraries

* **[`simplibs-rules`](https://pypi.org/project/simplibs-rules/)** — the rules every type is built from.
* **[`simplibs-exception`](https://pypi.org/project/simplibs-exception/)** — the structured error card of `str_one_of` and `int_one_of`.
* **[`simplibs-validate`](https://pypi.org/project/simplibs-validate/)** — the validator that enforces the types (`validate_call`, `validate_dataclass`); not a dependency.

---

## ☯️ About simplibs

All libraries in the **simplibs** (Simple Libraries) ecosystem share a common
engineering philosophy:

* **Dyslexia-friendly:**
We actively minimize cognitive load. Code is atomized into small, self-contained units,
files are named directly after the logical task they perform, and explanations describe
*why* something is designed, not just *what* it is.
* **Programmer's Zen:**
Nothing should be missing, and nothing should be superfluous. We value clean execution
paths and robust, understandable code architectures over rushed, messy feature sets.
* **Defensive Style:**
We actively anticipate edge cases and failure modes so that only safe operational paths
remain. Our code is built to degrade gracefully rather than crash unexpectedly.
* **Minimalism:**
Find the most direct path to the goal in as few operational steps as possible without
taking shortcuts on safety, readability, or completeness.
* **Code as Craft:**
Code should be pleasant to look at, readable at a glance, and evoke structural harmony.
We treat software engineering as a precision trade.

---

### 🤝 Contributing & Community

This is an **open-source project** built with love and care. We strongly believe in
community collaboration and welcome any feedback, bug reports, or feature ideas!

* **Want to contribute?** Feel free to open an Issue or submit a Pull Request.
* **Want to get in touch?** If you'd like to discuss the project further, collaborate,
  or just say hello, feel free to open a GitHub Issue or start a Discussion.

---

### 📝 License

This library is released under the **MIT License**. Build great things!

---

