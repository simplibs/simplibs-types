from typing import Any
from simplibs.types.primitive.bytes.direct.bytes_empty import bytes_empty
from simplibs.validate.testing import assert_type_contract


def test_bytes_empty_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=bytes_empty,
        valid_values=[
            b"",
            bytes(),
        ],
        invalid_values=[
            b"a",
            b"hello",
            bytes([1, 2, 3]),
        ],
        expected_error_name="IS_EMPTY_ERROR",
        verbose=False,
    )
