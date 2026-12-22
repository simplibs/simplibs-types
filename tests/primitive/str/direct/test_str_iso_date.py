from typing import Any
from simplibs.types.primitive.str.direct.str_iso_date import str_iso_date
from simplibs.validate.testing import assert_type_contract


def test_str_iso_date_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_iso_date,
        valid_values=[
            "2026-12-20",
            "0001-01-01",
            "9999-12-31",
            "2024-02-29",
            "2023-02-31",  # Shape only: the calendar is not checked
        ],
        invalid_values=[
            "",
            "2026-13-01",
            "2026-00-10",
            "2026-12-00",
            "2026-12-32",
            "26-12-20",
            "2026/12/20",
            "2026-1-5",
            "20261220",
            "2026-12-20\n",
            "٢٠٢٦-١٢-٢٠",  # Non-ASCII digit
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )
