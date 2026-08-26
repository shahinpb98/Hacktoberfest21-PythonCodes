import pytest

from utils.arithmetic import OPERATIONS, apply_operation, format_operation


def test_operations_and_formatting():
    assert set(OPERATIONS) == {"add", "subtract", "multiply", "divide"}
    assert apply_operation("add", 2.0, 3.0) == 5.0
    assert format_operation("multiply", 2.0, 3.0) == "2.0 * 3.0 = 6.0"


def test_operation_errors():
    with pytest.raises(ZeroDivisionError):
        apply_operation("divide", 1.0, 0.0)
    with pytest.raises(ValueError):
        apply_operation("unknown", 1.0, 2.0)
