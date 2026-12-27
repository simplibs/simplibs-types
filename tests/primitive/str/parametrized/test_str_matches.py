from typing import Any
from simplibs.types.primitive.str.parametrized.str_matches import str_matches
from simplibs.validate.testing import assert_type_contract


def test_str_matches_contract(subtests: Any) -> None:
    digits_only = str_matches(r"^\d+$")

    assert_type_contract(
        subtests,
        type_=digits_only,
        valid_values=[
            "0",
            "12345",
        ],
        invalid_values=[
            "",
            "123a",
            "abc",
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )


def test_str_matches_searches_the_pattern_anywhere(subtests: Any) -> None:
    contains_digits = str_matches(r"[0-9]+")

    assert_type_contract(
        subtests,
        type_=contains_digits,
        valid_values=[
            "123",
            "abc123",
            "123abc",
        ],
        invalid_values=[
            "",
            "abc",
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )


def test_str_matches_anchored_pattern_rejects_a_trailing_newline(subtests: Any) -> None:
    digits_only = str_matches(r"\A[0-9]+\Z")

    assert_type_contract(
        subtests,
        type_=digits_only,
        valid_values=[
            "0",
            "12345",
        ],
        invalid_values=[
            "123\n",
            "123a",
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )


def test_str_matches_full_match_requires_the_whole_value(subtests: Any) -> None:
    digits_only = str_matches(r"[0-9]+", full_match=True)

    assert_type_contract(
        subtests,
        type_=digits_only,
        valid_values=[
            "0",
            "12345",
        ],
        invalid_values=[
            "abc123",
            "123abc",
            "123\n",
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )
