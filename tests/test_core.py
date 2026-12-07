from tallylib.core import average


def test_single_value():
    assert average([4]) == 4


def test_zeros():
    assert average([0, 0]) == 0
