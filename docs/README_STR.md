# 🔤 `types/primitive/str` — String types

Types for `str`: emptiness and blanks, character classes, naming styles, common formats, length and content. The largest folder of the library.

```python
from simplibs.types import str_not_empty, str_email, str_slug, str_length_range
```

## A note on patterns

The types that check a naming style or a format (`str_email`, `str_slug`, `str_semver`, `str_iso_date` …) match the **whole** string, and a trailing newline is refused: `"a@b.cz\n"` is not an email. Their digits are ASCII only, so `"٣"` is not a digit there.

## A note on formats

A format type checks the **shape**, not the existence. `str_email` accepts `a@b.cz`, but it does not know whether the address works; `str_iso_date` accepts `2023-02-31`; `str_hostname` and `str_phone_e164` check the structure only. Where more is needed, parse the value afterwards (`datetime.date.fromisoformat`, for instance).

## A note on `str_matches`

`str_matches(pattern)` **searches** for the pattern anywhere in the value, so `str_matches(r"[0-9]+")` also accepts `"abc123"`. To require the whole string, pass `full_match=True`: `str_matches(r"[0-9]+", full_match=True)` accepts `"123"` and refuses `"abc123"` and `"123\n"`.

---

## 🧭 Table of Contents

* [Emptiness and blanks](#emptiness-and-blanks)
* [Character classes](#character-classes)
* [Naming styles](#naming-styles)
* [Common formats](#common-formats)
* [Length](#length)
* [Content and values](#content-and-values)
* [Quick reference — all 39](#quick-reference--all-39)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../README.md#-primitive--scalar-types)

---

### Emptiness and blanks

Whether there is anything, and whether it is more than whitespace. 4 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `str_empty` | An empty string. | `""` | `" "`, `"a"`, `"hello"` |
| `str_not_empty` | A non-empty string. | `"a"`, `" "`, `"hello"` | `""` |
| `str_blank` | A blank string (empty or whitespace-only). | `""`, `" "`, `" \t\n "` | `"a"`, `" a "`, `"hello"` |
| `str_not_blank` | A string that is neither empty nor whitespace-only. | `"a"`, `" hello "`, `"123"` | `""`, `" "`, `" \t\n "` |

**Example usage:**
```python
from simplibs.types import str_not_blank
from simplibs.validate import validate_call

@validate_call
def greet(name: str_not_blank) -> None: ...

greet("Ada")    # fine
greet("   ")    # raises ValidationError: only whitespace
```

[▲ Back to top](#-table-of-contents)

---

### Character classes

What the characters are, and where the text lies. 12 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `str_alpha` | A string consisting entirely of alphabetic characters. | `"abc"`, `"Python"`, `"Hello"` | `""`, `"abc123"`, `"hello world"` |
| `str_alnum` | A string consisting entirely of alphanumeric characters. | `"abc123"`, `"Python3"`, `"12345"` | `""`, `"abc 123"`, `"hello_world"` |
| `str_digit` | A string consisting entirely of digit characters. | `"0"`, `"1234567890"` | `""`, `"123a"`, `"-123"` |
| `str_ascii` | A string consisting entirely of ASCII characters. | `""`, `"Hello World"`, `"123!@#"` | `"Příliš žluťoučký kůň"`, `"emoji 😀"` |
| `str_printable` | A string consisting entirely of printable characters. | `""`, `"Hello World!"`, `"1234567890"` | `"hello\nworld"`, `"test\tline"`, `"\x00"` |
| `str_lower` | A string that is entirely lowercase. | `"hello"`, `"hello world 123!"`, `"abc"` | `""`, `"Hello"`, `"HELLO"` |
| `str_upper` | A string that is entirely uppercase. | `"HELLO"`, `"HELLO WORLD 123!"`, `"ABC"` | `""`, `"Hello"`, `"hello"` |
| `str_title` | A string in title case. | `"Hello World"`, `"Python Programming"`, `"Title Case Test"` | `""`, `"hello world"`, `"HELLO WORLD"` |
| `str_whitespace` | A string consisting entirely of whitespace characters. | `" "`, `" "`, `"\t\n\r"` | `""`, `" a "`, `"hello"` |
| `str_no_whitespace` | A string containing no whitespace characters at all. | `""`, `"hello"`, `"123-abc_xyz"` | `"word\n"`, `"hello world"`, `" "` |
| `str_single_line` | A single-line string (no line breaks). | `""`, `"Hello World"`, `" spaces and \t tabs "` | `"one line\n"`, `"hello\nworld"`, `"line1\rline2"` |
| `str_identifier` | A string that is a valid Python identifier. | `"foo"`, `"_bar"`, `"variable_123"` | `""`, `"123variable"`, `"foo-bar"` |

**Example usage:**
```python
from simplibs.types import str_single_line
from simplibs.validate import validate_call

@validate_call
def set_title(title: str_single_line) -> None: ...

set_title("A short title")    # fine
set_title("two\nlines")       # raises ValidationError: more than one line
```

[▲ Back to top](#-table-of-contents)

---

### Naming styles

How an identifier or a name is written. 5 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `str_snake_case` | A snake_case string. | `"my_variable_name"`, `"var"`, `"variable_123"` | `"my_var\n"`, `""`, `"123_variable"` |
| `str_upper_snake_case` | An UPPER_SNAKE_CASE string. | `"MAX_SIZE"`, `"A"`, `"HTTP_2_PORT"` | `""`, `"max_size"`, `"Max_Size"` |
| `str_camel_case` | A camelCase string. | `"camelCase"`, `"a"`, `"myVar2"` | `""`, `"CamelCase"`, `"snake_case"` |
| `str_pascal_case` | A PascalCase string. | `"PascalCase"`, `"A"`, `"MyVar2"` | `""`, `"pascalCase"`, `"Pascal_Case"` |
| `str_slug` | A URL-friendly slug string. | `"my-blog-post"`, `"article-123"`, `"simple"` | `"my-slug\n"`, `""`, `"-my-blog-post"` |

**Example usage:**
```python
from simplibs.types import str_slug
from simplibs.validate import validate_call

@validate_call
def publish(slug: str_slug) -> None: ...

publish("my-first-post")    # fine
publish("My First Post")    # raises ValidationError: not a slug
```

[▲ Back to top](#-table-of-contents)

---

### Common formats

Strings with a known shape. 9 types.

| Type | Description | Accepts | Rejects |
|------|-------------|---------|---------|
| `str_email` | A string matching a basic email address shape. | `"user@example.com"`, `"john.doe@sub.domain.org"`, `"a@b.cz"` | `"a@b.cz\n"`, `""`, `"invalid.email"` |
| `str_url` | A string matching a basic HTTP(S) URL shape. | `"http://example.com"`, `"https://example.com/path?query=1#hash"`, `"https://sub.domain.org/test"` | `"https://example.com\n"`, `""`, `"ftp://example.com"` |
| `str_uuid` | A string in canonical UUID format. | `"123e4567-e89b-12d3-a456-426614174000"`, `"123E4567-E89B-12D3-A456-426614174000"`, `"00000000-0000-0000-0000-000000000000"` | `"12345678-1234-1234-1234-123456789abc\n"`, `""`, `"123e4567e89b12d3a456426614174000"` |
| `str_hex_color` | A string in 6-digit hex color format. | `"#ffffff"`, `"#000000"`, `"#FF0000"` | `"#ffffff\n"`, `"ffffff"`, `"#fff"` |
| `str_hex` | A string of hexadecimal digits. | `"0"`, `"ff"`, `"DEADBEEF"` | `""`, `"0x1f"`, `"#fff"` |
| `str_hostname` | A hostname string. | `"localhost"`, `"example.com"`, `"sub.domain.example.org"` | `""`, `"-bad.com"`, `"bad-.com"` |
| `str_phone_e164` | A phone number in the E.164 format. | `"+420123456789"`, `"+14155552671"`, `"+12"` | `""`, `"420123456789"`, `"+0123456"` |
| `str_semver` | A semantic version string. | `"0.0.0"`, `"1.2.3"`, `"10.20.30"` | `""`, `"1"`, `"1.2"` |
| `str_iso_date` | A date string in the ISO 8601 format `YYYY-MM-DD`. | `"2026-12-20"`, `"0001-01-01"`, `"9999-12-31"` | `""`, `"2026-13-01"`, `"2026-00-10"` |

**Example usage:**
```python
from simplibs.types import str_email, str_semver
from simplibs.validate import validate_call

@validate_call
def release(contact: str_email, version: str_semver) -> None: ...

release("dev@example.com", "1.4.0-rc.1")    # fine
release("dev@example.com", "v1.4")          # raises ValidationError: not a semantic version
```

[▲ Back to top](#-table-of-contents)

---

### Length

An exact length, a minimum, a maximum or a range. The bounds are inclusive. 4 types.

| Factory | Description | Example | Accepts | Rejects |
|---------|-------------|---------|---------|---------|
| `str_length(exact: int)` | A string with an exact length. | `str_length(4)` | `"abcd"`, `"1234"` | `""`, `"abc"`, `"abcde"` |
| `str_min_length(min_length: int)` | A string with a minimum length. | `str_min_length(3)` | `"abc"`, `"abcd"` | `""`, `"ab"` |
| `str_max_length(max_length: int)` | A string with a maximum length. | `str_max_length(3)` | `""`, `"a"`, `"abc"` | `"abcd"` |
| `str_length_range(min_length: int, max_length: int)` | A string whose length falls within a given inclusive range. | `str_length_range(3, 5)` | `"abc"`, `"abcd"`, `"abcde"` | `""`, `"ab"`, `"abcdef"` |

**Example usage:**
```python
from simplibs.types import str_length_range
from simplibs.validate import validate_call

Username = str_length_range(3, 20)

@validate_call
def sign_up(username: Username) -> None: ...

sign_up("ada")    # fine
sign_up("ab")     # raises ValidationError: shorter than 3
```

[▲ Back to top](#-table-of-contents)

---

### Content and values

What the text contains, how it starts or ends, a pattern, or a closed set of allowed values. 5 types.

| Factory | Description | Example | Accepts | Rejects |
|---------|-------------|---------|---------|---------|
| `str_contains(substring: str)` | A string that must contain a given substring. | `str_contains("error")` | `"error"`, `"internal error occurred"`, `"syntax_error_log"` | `""`, `"ERROR"`, `"warning"` |
| `str_starts_with(prefix: str)` | A string that must start with a given prefix. | `str_starts_with("https://")` | `"https://"`, `"https://example.com"` | `""`, `"http://example.com"`, `"HTTPS://example.com"` |
| `str_ends_with(suffix: str)` | A string that must end with a given suffix. | `str_ends_with(".pdf")` | `".pdf"`, `"document.pdf"`, `"my.file.pdf"` | `""`, `"document.pdf.txt"`, `"document.PDF"` |
| `str_matches(pattern: str, full_match: bool = False)` | A string in which a given regular expression finds a match. | `str_matches(r"^\d+$")` | `"0"`, `"12345"` | `""`, `"123a"`, `"abc"` |
| `str_one_of(*options: str)` | A string restricted to a fixed set of allowed values. | `str_one_of("pending", "active", "closed")` | `"pending"`, `"active"`, `"closed"` | `""`, `"PENDING"`, `"unknown"` |

**Example usage:**
```python
from simplibs.types import str_one_of
from simplibs.validate import validate_call

Status = str_one_of("pending", "active", "closed")

@validate_call
def set_status(status: Status) -> None: ...

set_status("active")    # fine
set_status("deleted")   # raises ValidationError: not one of the allowed values
```

[▲ Back to top](#-table-of-contents)

---

### Quick reference — all 39

| Group | Count | Types |
|-------|-------|-------|
| Emptiness and blanks | 4 | `str_empty` `str_not_empty` `str_blank` `str_not_blank` |
| Character classes | 12 | `str_alpha` `str_alnum` `str_digit` `str_ascii` `str_printable` `str_lower` `str_upper` `str_title` `str_whitespace` `str_no_whitespace` `str_single_line` `str_identifier` |
| Naming styles | 5 | `str_snake_case` `str_upper_snake_case` `str_camel_case` `str_pascal_case` `str_slug` |
| Common formats | 9 | `str_email` `str_url` `str_uuid` `str_hex_color` `str_hex` `str_hostname` `str_phone_e164` `str_semver` `str_iso_date` |
| Length | 4 | `str_length` `str_min_length` `str_max_length` `str_length_range` |
| Content and values | 5 | `str_contains` `str_starts_with` `str_ends_with` `str_matches` `str_one_of` |
| **Total** | **39** | |

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

One error is raised by this package itself. Any other bad argument to a factory (`str_length_range(5, 2)`) is reported by `simplibs-rules` with its own `RULES_…` error name. A value that does not fit a type is reported by the validator that checks the annotation (`validate_call` raises a `ValidationError`).

| Error name | Class | Wraps | Raised when |
|------------|-------|-------|-------------|
| `TYPES_ONE_OF_REQUIRES_OPTIONS_ERROR` | `ParamError` | `ValueError` | `str_one_of()` is called without a single allowed value |

[⬅️ Back to main README](../README.md#-primitive--scalar-types)
