# 🔢 `types/primitive/int` — Integer types

Types for `int`: sign and zero, parity, the usual bit widths, ready-made ranges for everyday quantities (a port, a month, a percentage), comparisons, divisibility and a fixed set of values.

```python
from simplibs.types import int_positive, int_port, int_in_range
```

## A note on `bool`

In Python `True` is an `int`, so `True + 1` works, and a `True` that slips into a port or a count is almost always a mistake. Every type here therefore refuses `True` and `False` explicitly (the rule is `is_integer`), and the tests of every type say so.

## A note on floats

These types take an `int`. `5.0` is a `float` and is refused. For a value that may be either, use the [`int_float_*` types](README_INT_FLOAT.md).

## A note on the bit widths

The name reads `int_` plus the width: `int_uint8` is the unsigned 8-bit integer, `int_int8` the signed one, and so on up to 64 bits.

---

## 🧭 Table of Contents

* [Sign and zero](#sign-and-zero)
* [Parity](#parity)
* [Bit widths](#bit-widths)
* [Everyday ranges](#everyday-ranges)
* [Comparisons](#comparisons)
* [Range, divisibility and fixed values](#range-divisibility-and-fixed-values)
* [Quick reference — all 36](#quick-reference--all-36)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../README.md#-primitive--scalar-types)

---

### Sign and zero

Whether the number is above, below or at zero. 6 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `int_positive` | A positive integer (strictly greater than zero). | `1`, `10`, `1000` | `0`, `-1`, `-10` |
| `int_negative` | A negative integer (strictly less than zero). | `-1`, `-10`, `-1000` | `0`, `1`, `100` |
| `int_non_negative` | A non-negative integer (zero or positive). | `0`, `1`, `100` | `-1`, `-10`, `-100` |
| `int_non_positive` | A non-positive integer (zero or negative). | `0`, `-1`, `-100` | `1`, `10`, `100` |
| `int_zero` | An integer equal to zero. | `0` | `1`, `-1`, `100` |
| `int_not_zero` | An integer that is not zero. | `1`, `-1`, `100` | `0`, `True`, `False` |

**Example usage:**
```python
from simplibs.types import int_positive
from simplibs.validate import validate_call

@validate_call
def set_quantity(amount: int_positive) -> None: ...

set_quantity(3)       # fine
set_quantity(0)       # raises ValidationError: not above zero
set_quantity(True)    # raises ValidationError: a bool is not a number
```

[▲ Back to top](#-table-of-contents)

---

### Parity

Even and odd, alone or together with a sign. 5 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `int_even` | An even integer. | `0`, `2`, `-2` | `1`, `-1`, `3` |
| `int_odd` | An odd integer. | `1`, `-1`, `3` | `0`, `2`, `-2` |
| `int_positive_even` | A positive, even integer. | `2`, `4`, `100` | `0`, `-2`, `1` |
| `int_positive_odd` | A positive, odd integer. | `1`, `3`, `99` | `0`, `-1`, `2` |
| `int_non_negative_even` | A non-negative, even integer. | `0`, `2`, `100` | `-2`, `1`, `True` |

**Example usage:**
```python
from simplibs.types import int_positive_even
from simplibs.validate import validate_call

@validate_call
def pair_up(count: int_positive_even) -> None: ...

pair_up(4)    # fine
pair_up(3)    # raises ValidationError: odd
```

[▲ Back to top](#-table-of-contents)

---

### Bit widths

The signed and unsigned ranges of 8, 16, 32 and 64 bits. 8 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `int_uint8` | An integer in the unsigned 8-bit range. | `0`, `128`, `255` | `-1`, `256`, `True` |
| `int_int8` | An integer in the signed 8-bit range. | `-128`, `0`, `127` | `-129`, `128`, `True` |
| `int_uint16` | An integer in the unsigned 16-bit range. | `0`, `1`, `65535` | `-1`, `65536`, `True` |
| `int_int16` | An integer in the signed 16-bit range. | `-32768`, `0`, `32767` | `-32769`, `32768`, `True` |
| `int_uint32` | An integer in the unsigned 32-bit range. | `0`, `1`, `4294967295` | `-1`, `4294967296`, `True` |
| `int_int32` | An integer in the signed 32-bit range. | `-2147483648`, `0`, `2147483647` | `-2147483649`, `2147483648`, `True` |
| `int_uint64` | An integer in the unsigned 64-bit range. | `0`, `1`, `18446744073709551615` | `-1`, `18446744073709551616`, `True` |
| `int_int64` | An integer in the signed 64-bit range. | `-9223372036854775808`, `0`, `9223372036854775807` | `-9223372036854775809`, `9223372036854775808`, `True` |

**Example usage:**
```python
from simplibs.types import int_uint8
from simplibs.validate import validate_call

@validate_call
def set_channel(value: int_uint8) -> None: ...

set_channel(255)    # fine
set_channel(256)    # raises ValidationError: above 255
```

[▲ Back to top](#-table-of-contents)

---

### Everyday ranges

Quantities with a natural range. All bounds are inclusive. 8 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `int_percentage` | An integer representing a percentage. | `0`, `50`, `100` | `-1`, `101`, `-50` |
| `int_port` | An integer representing a network port number. | `0`, `80`, `443` | `-1`, `65536`, `100000` |
| `int_year` | An integer representing a calendar year. | `1`, `2026`, `9999` | `0`, `10000`, `-1` |
| `int_month` | An integer representing a calendar month. | `1`, `6`, `12` | `0`, `13`, `-1` |
| `int_day_of_month` | An integer representing a day of the month. | `1`, `15`, `31` | `0`, `32`, `-1` |
| `int_hour` | An integer representing an hour (24-hour clock). | `0`, `12`, `23` | `-1`, `24`, `100` |
| `int_minute` | An integer representing a minute. | `0`, `30`, `59` | `-1`, `60`, `True` |
| `int_second` | An integer representing a second. | `0`, `30`, `59` | `-1`, `60`, `True` |

**Example usage:**
```python
from simplibs.types import int_port
from simplibs.validate import validate_call

@validate_call
def listen(port: int_port) -> None: ...

listen(8080)     # fine
listen(70000)    # raises ValidationError: above 65535
```

[▲ Back to top](#-table-of-contents)

---

### Comparisons

A comparison with a value that you choose, or equality and inequality. 6 types.

| Factory | Description | Example | Accepts | Rejects |
|---------|-------------|---------|---------|---------|
| `int_gt(threshold: int)` | An integer strictly greater than a given threshold. | `int_gt(0)` | `1`, `10`, `100` | `0`, `-1`, `-10` |
| `int_ge(threshold: int)` | An integer greater than or equal to a given threshold. | `int_ge(0)` | `0`, `1`, `100` | `-1`, `-10`, `True` |
| `int_lt(threshold: int)` | An integer strictly less than a given threshold. | `int_lt(100)` | `-10`, `0`, `99` | `100`, `101`, `True` |
| `int_le(threshold: int)` | An integer less than or equal to a given threshold. | `int_le(100)` | `-10`, `0`, `100` | `101`, `200`, `True` |
| `int_eq(expected: int)` | An integer equal to a specific expected value. | `int_eq(7)` | `7` | `0`, `6`, `8` |
| `int_ne(forbidden: int)` | An integer that must not equal a specific value. | `int_ne(13)` | `0`, `12`, `14` | `13`, `True`, `False` |

**Example usage:**
```python
from simplibs.types import int_ge
from simplibs.validate import validate_call

Adult = int_ge(18)

@validate_call
def enter(age: Adult) -> None: ...

enter(18)    # fine
enter(17)    # raises ValidationError: below 18
```

[▲ Back to top](#-table-of-contents)

---

### Range, divisibility and fixed values

A range with bounds that you choose, a divisor, or a closed set of allowed values. 3 types.

| Factory | Description | Example | Accepts | Rejects |
|---------|-------------|---------|---------|---------|
| `int_in_range(min_val: int, max_val: int)` | An integer within a given inclusive range. | `int_in_range(0, 100)` | `0`, `50`, `100` | `-1`, `101`, `True` |
| `int_divisible_by(divisor: int)` | An integer evenly divisible by a given divisor. | `int_divisible_by(5)` | `0`, `5`, `10` | `1`, `2`, `-3` |
| `int_one_of(*options: int)` | An integer restricted to a fixed set of allowed values. | `int_one_of(1, 2, 3)` | `1`, `2`, `3` | `0`, `4`, `-1` |

**Example usage:**
```python
from simplibs.types import int_in_range, int_one_of
from simplibs.validate import validate_call

Dice = int_in_range(1, 6)
Level = int_one_of(1, 2, 3)

@validate_call
def roll(value: Dice, level: Level) -> None: ...

roll(4, 2)    # fine
roll(7, 2)    # raises ValidationError: above 6
roll(4, 5)    # raises ValidationError: not one of 1, 2, 3
```

[▲ Back to top](#-table-of-contents)

---

### Quick reference — all 36

| Group | Count | Types |
|-------|-------|-------|
| Sign and zero | 6 | `int_positive` `int_negative` `int_non_negative` `int_non_positive` `int_zero` `int_not_zero` |
| Parity | 5 | `int_even` `int_odd` `int_positive_even` `int_positive_odd` `int_non_negative_even` |
| Bit widths | 8 | `int_uint8` `int_int8` `int_uint16` `int_int16` `int_uint32` `int_int32` `int_uint64` `int_int64` |
| Everyday ranges | 8 | `int_percentage` `int_port` `int_year` `int_month` `int_day_of_month` `int_hour` `int_minute` `int_second` |
| Comparisons | 6 | `int_gt` `int_ge` `int_lt` `int_le` `int_eq` `int_ne` |
| Range, divisibility and fixed values | 3 | `int_in_range` `int_divisible_by` `int_one_of` |
| **Total** | **36** | |

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

One error is raised by this package itself. Any other bad argument to a factory (`int_in_range(10, 0)`) is reported by `simplibs-rules` with its own `RULES_…` error name. A value that does not fit a type is reported by the validator that checks the annotation (`validate_call` raises a `ValidationError`).

| Error name | Class | Wraps | Raised when |
|------------|-------|-------|-------------|
| `TYPES_ONE_OF_REQUIRES_OPTIONS_ERROR` | `ParamError` | `ValueError` | `int_one_of()` is called without a single allowed value |

[⬅️ Back to main README](../README.md#-primitive--scalar-types)
