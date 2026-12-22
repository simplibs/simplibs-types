# 🔘 `types/primitive/bool` — Boolean types

Two types for a `bool` that must have one fixed value: a flag that has to be on, a switch that has to be off. Both refuse everything that is not a `bool`, so `1` and `0` do not pass.

```python
from simplibs.types import bool_true, bool_false
```

## A note on what counts as a bool

`bool` is a subclass of `int`, but not the other way round: `True` is an `int`, while `1` is not a `bool`. These types accept the two `bool` objects only.

---

## 🧭 Table of Contents

* [Fixed values](#fixed-values)
* [Quick reference — all 2](#quick-reference--all-2)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../README.md#-primitive--scalar-types)

---

### Fixed values

A `bool` that has to be `True`, and one that has to be `False`. 2 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `bool_true` | A boolean that must be True. | `True` | `False`, `1`, `0` |
| `bool_false` | A boolean that must be False. | `False` | `True`, `1`, `0` |

**Example usage:**
```python
from simplibs.types import bool_true
from simplibs.validate import validate_call

@validate_call
def accept_terms(agreed: bool_true) -> None: ...

accept_terms(True)     # fine
accept_terms(False)    # raises ValidationError: it must be True
accept_terms(1)        # raises ValidationError: an int is not a bool
```

[▲ Back to top](#-table-of-contents)

---

### Quick reference — all 2

| Group | Count | Types |
|-------|-------|-------|
| Fixed values | 2 | `bool_true` `bool_false` |
| **Total** | **2** | |

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

This package raises no errors of its own: it has no factories that could be called wrongly. A value that does not fit a type is reported by the validator that checks the annotation (`validate_call` raises a `ValidationError`).

[⬅️ Back to main README](../README.md#-primitive--scalar-types)
