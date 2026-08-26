import pytest

from conftest import load_script

calculator = load_script("casecalulator.py")


@pytest.mark.parametrize("x, y, expected", [(2, 3, 5), (-1, 1, 0), (2.5, 0.5, 3.0)])
def test_add(x, y, expected):
    assert calculator.add(x, y) == expected


@pytest.mark.parametrize("x, y, expected", [(5, 3, 2), (3, 5, -2), (2.5, 0.5, 2.0)])
def test_subtract(x, y, expected):
    assert calculator.subtract(x, y) == expected


@pytest.mark.parametrize("x, y, expected", [(4, 3, 12), (-2, 3, -6), (0, 7, 0)])
def test_multiply(x, y, expected):
    assert calculator.multiply(x, y) == expected


@pytest.mark.parametrize("x, y, expected", [(6, 3, 2), (7, 2, 3.5), (-6, 3, -2)])
def test_divide(x, y, expected):
    assert calculator.divide(x, y) == expected


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        calculator.divide(1, 0)
