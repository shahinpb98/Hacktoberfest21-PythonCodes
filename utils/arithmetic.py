"""Operations shared by the calculator example."""

from collections import namedtuple

Operation = namedtuple("Operation", ["name", "symbol", "func"])

OPERATIONS = {
    "add": Operation("add", "+", lambda x, y: x + y),
    "subtract": Operation("subtract", "-", lambda x, y: x - y),
    "multiply": Operation("multiply", "*", lambda x, y: x * y),
    "divide": Operation("divide", "/", lambda x, y: x / y),
}


def apply_operation(name: str, x: float, y: float) -> float:
    """Apply a named arithmetic operation."""
    try:
        operation = OPERATIONS[name]
    except KeyError as exc:
        raise ValueError(f"Unknown operation: {name}") from exc
    return operation.func(x, y)


def format_operation(name: str, x: float, y: float) -> str:
    """Format an arithmetic operation and its result."""
    operation = OPERATIONS.get(name)
    if operation is None:
        raise ValueError(f"Unknown operation: {name}")
    return f"{x} {operation.symbol} {y} = {apply_operation(name, x, y)}"
