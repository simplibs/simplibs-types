from typing import Any
from simplibs.types.primitive.str.parametrized.str_ends_with import str_ends_with
from simplibs.validate.testing import assert_type_contract


def test_str_ends_with_contract(subtests: Any) -> None:
    pdf_filename = str_ends_with(".pdf")

    assert_type_contract(
        subtests,
        type_=pdf_filename,
        valid_values=[
            ".pdf",
            "document.pdf",
            "my.file.pdf",
        ],
        invalid_values=[
            "",
            "document.pdf.txt",
            "document.PDF",
        ],
        expected_error_name="ENDS_WITH_ERROR",
        verbose=False,
    )
