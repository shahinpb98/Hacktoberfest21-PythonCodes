import pytest

from conftest import load_script

crt = load_script("chinese_remainder_theorem.py")


@pytest.mark.parametrize(
    "a, b, expected",
    [(10, 6, (-1, 2)), (7, 5, (-2, 3)), (5, 0, (1, 0)), (1, 1, (0, 1))],
)
def test_extended_euclid(a, b, expected):
    assert crt.extended_euclid(a, b) == expected


@pytest.mark.parametrize("a, b", [(10, 6), (7, 5), (35, 12), (240, 46)])
def test_extended_euclid_satisfies_bezout_identity(a, b):
    from math import gcd

    x, y = crt.extended_euclid(a, b)
    assert a * x + b * y == gcd(a, b)


@pytest.mark.parametrize(
    "n1, r1, n2, r2, expected",
    [(5, 1, 7, 3, 31), (6, 1, 4, 3, 14), (3, 2, 5, 3, 8), (11, 0, 13, 0, 0)],
)
def test_chinese_remainder_theorem(n1, r1, n2, r2, expected):
    assert crt.chinese_remainder_theorem(n1, r1, n2, r2) == expected
    assert crt.chinese_remainder_theorem2(n1, r1, n2, r2) == expected


@pytest.mark.parametrize("n1, r1, n2, r2", [(5, 1, 7, 3), (3, 2, 5, 3), (9, 4, 7, 2)])
def test_chinese_remainder_theorem_result_matches_the_congruences(n1, r1, n2, r2):
    n = crt.chinese_remainder_theorem(n1, r1, n2, r2)
    assert n % n1 == r1 % n1
    assert n % n2 == r2 % n2
    assert 0 <= n < n1 * n2


@pytest.mark.parametrize("a, n, expected", [(2, 5, 3), (8, 7, 1), (3, 10, 7)])
def test_invert_modulo(a, n, expected):
    assert crt.invert_modulo(a, n) == expected
    assert a * crt.invert_modulo(a, n) % n == 1
