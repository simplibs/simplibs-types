# 💾 `types/primitive/bytes` — Byte-string types

Types for `bytes`: whether it is empty and how long it is. The type is exactly `bytes`; a `bytearray` or a `str` is refused.

```python
from simplibs.types import bytes_not_empty, bytes_length_range
```

## A note on `bytearray`

`bytearray` is a different type and is refused, even when its content would fit. Convert it with `bytes(...)` before it reaches the function.

---

## 🧭 Table of Contents

* [Emptiness](#emptiness)
* [Length](#length)
* [Quick reference — all 6](#quick-reference--all-6)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../README.md#-primitive--scalar-types)

---

### Emptiness

Whether there is anything at all. 2 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `bytes_empty` | Empty bytes. | `b""`, `bytes()` | `b"a"`, `b"hello"`, `bytes([1, 2, 3])` |
| `bytes_not_empty` | Non-empty bytes. | `b"a"`, `b"hello"`, `bytes([1, 2, 3])` | `b""`, `bytes()` |

**Example usage:**
```python
from simplibs.types import bytes_not_empty
from simplibs.validate import validate_call

@validate_call
def send(payload: bytes_not_empty) -> None: ...

send(b"data")    # fine
send(b"")        # raises ValidationError: empty
```

[▲ Back to top](#-table-of-contents)

---

### Length

An exact length, a minimum, a maximum or a range. The bounds are inclusive. 4 types.

| Factory | Description | Example | Accepts | Rejects |
|---------|-------------|---------|---------|---------|
| `bytes_length(exact: int)` | Bytes with an exact length. | `bytes_length(2)` | `b"ab"`, `b"\x00\x01"` | `b""`, `b"a"`, `b"abc"` |
| `bytes_min_length(min_length: int)` | Bytes with a minimum length. | `bytes_min_length(2)` | `b"ab"`, `b"abc"` | `b""`, `b"a"` |
| `bytes_max_length(max_length: int)` | Bytes with a maximum length. | `bytes_max_length(2)` | `b""`, `b"a"`, `b"ab"` | `b"abc"` |
| `bytes_length_range(min_length: int, max_length: int)` | Bytes whose length falls within a given inclusive range. | `bytes_length_range(2, 4)` | `b"ab"`, `b"abc"`, `b"abcd"` | `b""`, `b"a"`, `b"abcde"` |

**Example usage:**
```python
from simplibs.types import bytes_length_range
from simplibs.validate import validate_call

Token = bytes_length_range(16, 32)

@validate_call
def store(token: Token) -> None: ...

store(b"0123456789abcdef")    # fine: 16 bytes
store(b"short")               # raises ValidationError: shorter than 16
```

[▲ Back to top](#-table-of-contents)

---

### Quick reference — all 6

| Group | Count | Types |
|-------|-------|-------|
| Emptiness | 2 | `bytes_empty` `bytes_not_empty` |
| Length | 4 | `bytes_length` `bytes_min_length` `bytes_max_length` `bytes_length_range` |
| **Total** | **6** | |

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

This package raises no errors of its own. A bad argument to a factory (`bytes_length_range(5, 2)`) is reported by `simplibs-rules` with its own `RULES_…` error name. A value that does not fit a type is reported by the validator that checks the annotation (`validate_call` raises a `ValidationError`).

[⬅️ Back to main README](../README.md#-primitive--scalar-types)
