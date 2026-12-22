from typing import Any
from simplibs.types.primitive.bytes.direct.bytes_not_empty import bytes_not_empty
from simplibs.validate.testing import assert_type_contract


def test_bytes_not_empty_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=bytes_not_empty,
        valid_values=[
            b"a",
            b"hello",
            bytes([1, 2, 3]),
        ],
        invalid_values=[
            b"",      # Fails on NOT_EMPTY
            bytes(),  # Fails on NOT_EMPTY
            True,     # Fails on IS_INSTANCE (a bool is not a float)
        ],
        expected_error_name=[
            "NOT_EMPTY_ERROR",
            "NOT_EMPTY_ERROR",
            "IS_INSTANCE_ERROR",
        ],
        verbose=False,
    )
