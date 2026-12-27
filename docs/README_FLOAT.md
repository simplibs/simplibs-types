# 🧮 `types/primitive/float` — Float types

Types for `float`: sign and zero, the special values (`NaN`, infinity), ready-made ranges for the usual quantities, and comparisons against a limit.

```python
from simplibs.types import float_positive, float_probability, float_in_range
```

## A note on integers

These types take a `float`. A plain `5` is an `int` and is refused, even though `5.0` passes. For a value that may be either, use the [`int_float_*` types](README_INT_FLOAT.md). A `bool` is not a `float` either, so `True` is refused.

## A note on `NaN`

A comparison with `NaN` is never true, so a range written naively lets it through. The ranges and comparisons here refuse `NaN`: `float_percentage`, `float_probability`, `float_latitude`, `float_longitude`, `float_in_range` and the comparison factories. A `NaN` given as a bound or a limit to a factory is refused too, when the type is built. The one exception is `float_not_zero`: `NaN` is not zero, so it passes. Where only real numbers make sense, `float_finite` is the type to use.

## A note on negative zero

`float_zero` accepts `0.0` and `-0.0`, because they are equal.

---

## 🧭 Table of Contents

* [Sign and zero](#sign-and-zero)
* [Special values](#special-values)
* [Everyday ranges](#everyday-ranges)
* [Comparisons](#comparisons)
* [Range](#range)
* [Quick reference — all 18](#quick-reference--all-18)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../README.md#-primitive--scalar-types)

---

### Sign and zero

Whether the number is above, below or at zero. 6 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `float_positive` | A positive float (strictly greater than zero). | `0.00001`, `1.0`, `100.5` | `0.0`, `-0.00001`, `-1.0` |
| `float_negative` | A negative float (strictly less than zero). | `-0.00001`, `-1.0`, `-1000.5` | `0.0`, `0.00001`, `1.0` |
| `float_non_negative` | A non-negative float (zero or positive). | `0.0`, `0.00001`, `42.0` | `-0.00001`, `-1.0`, `-100.0` |
| `float_non_positive` | A non-positive float (zero or negative). | `0.0`, `-0.00001`, `-42.0` | `0.00001`, `1.0`, `100.0` |
| `float_zero` | A float equal to zero. | `0.0`, `-0.0` | `0.00001`, `-0.00001`, `1.0` |
| `float_not_zero` | A float that is not zero. | `1.0`, `-1.0`, `100.5` | `0.0`, `-0.0`, `True` |

**Example usage:**
```python
from simplibs.types import float_positive
from simplibs.validate import validate_call

@validate_call
def set_price(price: float_positive) -> None: ...

set_price(9.99)    # fine
set_price(0.0)     # raises ValidationError: not above zero
set_price(5)       # raises ValidationError: an int is not a float
```

[▲ Back to top](#-table-of-contents)

---

### Special values

`NaN` and infinity. 3 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `float_finite` | A finite float (neither NaN nor infinite). | `0.0`, `36.6`, `-100.25` | `float("nan")`, `float("inf")`, `True` |
| `float_not_nan` | A float that is not NaN. | `0.0`, `1.5`, `float("inf")` | `float("nan")`, `True` |
| `float_not_infinite` | A float that is not +/-infinity. | `0.0`, `1.5`, `-100.25` | `float("inf")`, `float("-inf")`, `True` |

**Example usage:**
```python
from simplibs.types import float_finite
from simplibs.validate import validate_call

@validate_call
def measure(value: float_finite) -> None: ...

measure(36.6)             # fine
measure(float("inf"))     # raises ValidationError: infinite
measure(float("nan"))     # raises ValidationError: not a number
```

[▲ Back to top](#-table-of-contents)

---

### Everyday ranges

Quantities with a natural range. All bounds are inclusive. 4 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `float_probability` | A float representing a probability. | `0.0`, `0.5`, `0.99` | `-0.0001`, `1.0001`, `-0.5` |
| `float_percentage` | A float representing a percentage. | `0.0`, `50.0`, `99.9` | `-0.0001`, `100.0001`, `-15.0` |
| `float_latitude` | A float representing a geographic latitude. | `-90.0`, `0.0`, `50.0755` | `-90.0001`, `90.0001`, `-180.0` |
| `float_longitude` | A float representing a geographic longitude. | `-180.0`, `0.0`, `14.4378` | `-180.0001`, `180.0001`, `True` |

**Example usage:**
```python
from simplibs.types import float_probability
from simplibs.validate import validate_call

@validate_call
def chance(p: float_probability) -> None: ...

chance(0.25)    # fine
chance(1.5)     # raises ValidationError: above 1.0
```

[▲ Back to top](#-table-of-contents)

---

### Comparisons

A comparison with a limit that you choose. 4 types.

| Factory | Description | Example | Accepts | Rejects |
|---------|-------------|---------|---------|---------|
| `float_gt(threshold: float)` | A float strictly greater than a given threshold. | `float_gt(0.0)` | `0.1`, `1.0`, `100.5` | `0.0`, `-0.1`, `-10.0` |
| `float_ge(threshold: float)` | A float greater than or equal to a given threshold. | `float_ge(0.0)` | `0.0`, `0.1`, `100.5` | `-0.1`, `-10.0`, `True` |
| `float_lt(threshold: float)` | A float strictly less than a given threshold. | `float_lt(100.0)` | `-10.0`, `0.0`, `99.9` | `100.0`, `100.1`, `True` |
| `float_le(threshold: float)` | A float less than or equal to a given threshold. | `float_le(100.0)` | `-10.0`, `0.0`, `100.0` | `100.1`, `200.0`, `True` |

**Example usage:**
```python
from simplibs.types import float_ge
from simplibs.validate import validate_call

Adult = float_ge(18.0)

@validate_call
def enter(age: Adult) -> None: ...

enter(18.0)    # fine
enter(17.9)    # raises ValidationError: below 18.0
```

[▲ Back to top](#-table-of-contents)

---

### Range

A range with bounds that you choose. Both bounds are inclusive. 1 type.

| Factory | Description | Example | Accepts | Rejects |
|---------|-------------|---------|---------|---------|
| `float_in_range(min_val: float, max_val: float)` | A float within a given inclusive range. | `float_in_range(0.0, 1.0)` | `0.0`, `0.5`, `1.0` | `-0.1`, `1.1`, `True` |

**Example usage:**
```python
from simplibs.types import float_in_range
from simplibs.validate import validate_call

Volume = float_in_range(0.0, 11.0)

@validate_call
def set_volume(level: Volume) -> None: ...

set_volume(7.5)     # fine
set_volume(11.5)    # raises ValidationError: above 11.0
```

[▲ Back to top](#-table-of-contents)

---

### Quick reference — all 18

| Group | Count | Types |
|-------|-------|-------|
| Sign and zero | 6 | `float_positive` `float_negative` `float_non_negative` `float_non_positive` `float_zero` `float_not_zero` |
| Special values | 3 | `float_finite` `float_not_nan` `float_not_infinite` |
| Everyday ranges | 4 | `float_probability` `float_percentage` `float_latitude` `float_longitude` |
| Comparisons | 4 | `float_gt` `float_ge` `float_lt` `float_le` |
| Range | 1 | `float_in_range` |
| **Total** | **18** | |

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

This package raises no errors of its own. A bad argument to a factory (`float_in_range(1.0, 0.0)`) is reported by `simplibs-rules` with its own `RULES_…` error name. A value that does not fit a type is reported by the validator that checks the annotation (`validate_call` raises a `ValidationError`).

[⬅️ Back to main README](../README.md#-primitive--scalar-types)
