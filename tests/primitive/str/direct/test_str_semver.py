from typing import Any
from simplibs.types.primitive.str.direct.str_semver import str_semver
from simplibs.validate.testing import assert_type_contract


def test_str_semver_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=str_semver,
        valid_values=[
            "0.0.0",
            "1.2.3",
            "10.20.30",
            "1.0.0-alpha",
            "1.0.0-alpha.1",
            "1.0.0-0.3.7",
            "1.0.0+build.5",
            "1.0.0-rc.1+build.123",
        ],
        invalid_values=[
            "",
            "1",
            "1.2",
            "1.2.3.4",
            "01.2.3",
            "1.02.3",
            "1.2.3-",
            "1.2.3-01",
            "v1.2.3",
            "1.2.3+",
            "1.2.3-alpha..1",
            "1.2.3\n",
            "١.٢.٣",  # Non-ASCII digit
        ],
        expected_error_name="REGEX_ERROR",
        verbose=False,
    )
