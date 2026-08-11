from calculator import add, subtract, multiply, divide


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiply():
    assert multiply(4, 3) == 12


def test_divide():
    assert divide(6, 3) == 2


def test_divide_by_zero():
    try:
        divide(1, 0)
        assert False, "expected ValueError"
    except ValueError:
        pass
