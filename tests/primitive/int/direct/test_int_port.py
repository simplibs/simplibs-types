from typing import Any
from simplibs.types.primitive.int.direct.int_port import int_port
from simplibs.validate.testing import assert_type_contract


def test_int_port_contract(subtests: Any) -> None:
    assert_type_contract(
        subtests,
        type_=int_port,
        valid_values=[
            0,
            80,
            443,
            8080,
            65535,
        ],
        invalid_values=[
            -1,      # Fails on IN_RANGE
            65536,   # Fails on IN_RANGE
            100000,  # Fails on IN_RANGE
            True,    # Fails on IS_INTEGER (a bool is not a number)
            False,   # Fails on IS_INTEGER
        ],
        expected_error_name=[
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IN_RANGE_ERROR",
            "IS_INTEGER_ERROR",
            "IS_INTEGER_ERROR",
        ],
        verbose=False,
    )
