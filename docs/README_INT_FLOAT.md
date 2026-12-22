# 🔣 `types/primitive/int_float` — Int-or-float types

Types for a value that may be an `int` or a `float`: sign and zero, finiteness and a range. They are for the places where `5` and `5.0` are both fine.

```python
from simplibs.types import int_float_positive, int_float_in_range
```

## A note on the name

In Python a *number* also covers `complex`, `Decimal` and `Fraction`. These types accept exactly `int` and `float`, so the name says that: `int_float_*`.

## A note on `bool` and `NaN`

`True` and `False` are refused, as in the integer types. `NaN` is refused by every range and comparison; `int_float_finite` refuses both `NaN` and infinity.

---

## 🧭 Table of Contents

* [Sign and zero](#sign-and-zero)
* [Finiteness and range](#finiteness-and-range)
* [Quick reference — all 8](#quick-reference--all-8)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../README.md#-primitive--scalar-types)

---

### Sign and zero

Whether the number is above, below or at zero. 6 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `int_float_positive` | A positive number (int or float, strictly greater than zero). | `1`, `100`, `0.00001` | `0`, `0.0`, `-1` |
| `int_float_negative` | A negative number (int or float, strictly less than zero). | `-1`, `-100`, `-0.00001` | `0`, `0.0`, `1` |
| `int_float_non_negative` | A non-negative number (int or float, zero or positive). | `0`, `10`, `0.0` | `-1`, `-10`, `-0.00001` |
| `int_float_non_positive` | A non-positive number (int or float, zero or negative). | `0`, `-10`, `0.0` | `1`, `10`, `0.00001` |
| `int_float_zero` | A number (int or float) equal to zero. | `0`, `0.0`, `-0.0` | `1`, `-1`, `0.00001` |
| `int_float_not_zero` | A number (int or float) that is not zero. | `1`, `-1`, `0.00001` | `0`, `0.0`, `-0.0` |

**Example usage:**
```python
from simplibs.types import int_float_positive
from simplibs.validate import validate_call

@validate_call
def set_weight(kilos: int_float_positive) -> None: ...

set_weight(2)       # fine: an int
set_weight(2.5)     # fine: a float
set_weight(-1)      # raises ValidationError: not above zero
set_weight(True)    # raises ValidationError: a bool is not a number
```

[▲ Back to top](#-table-of-contents)

---

### Finiteness and range

Only real numbers, or a range with bounds that you choose. Both bounds are inclusive. 2 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `int_float_finite` | A finite number (int or float, neither NaN nor infinite). | `0`, `42`, `-100` | `float("nan")`, `float("inf")`, `float("-inf")` |

| Factory | Description | Example | Accepts | Rejects |
|---------|-------------|---------|---------|---------|
| `int_float_in_range(min_val, max_val)` | A number (int or float) within a given inclusive range. | `int_float_in_range(0, 100)` | `0`, `0.0`, `50` | `-1`, `-0.1`, `101` |

**Example usage:**
```python
from simplibs.types import int_float_in_range
from simplibs.validate import validate_call

Score = int_float_in_range(0, 100)

@validate_call
def grade(score: Score) -> None: ...

grade(87)       # fine
grade(99.5)     # fine
grade(101)      # raises ValidationError: above 100
```

[▲ Back to top](#-table-of-contents)

---

### Quick reference — all 8

| Group | Count | Types |
|-------|-------|-------|
| Sign and zero | 6 | `int_float_positive` `int_float_negative` `int_float_non_negative` `int_float_non_positive` `int_float_zero` `int_float_not_zero` |
| Finiteness and range | 2 | `int_float_finite` `int_float_in_range` |
| **Total** | **8** | |

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

This package raises no errors of its own. A bad argument to a factory (`int_float_in_range(10, 0)`) is reported by `simplibs-rules` with its own `RULES_…` error name. A value that does not fit a type is reported by the validator that checks the annotation (`validate_call` raises a `ValidationError`).

[⬅️ Back to main README](../README.md#-primitive--scalar-types)
