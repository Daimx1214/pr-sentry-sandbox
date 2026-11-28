from src.calc import clamp


def test_clamp_inside():
    assert clamp(5, 0, 10) == 5


def test_clamp_high():
    assert clamp(99, 0, 10) == 10

from src.calc import divide


def test_divide_by_zero_is_zero():
    assert divide(1, 0) == 0
