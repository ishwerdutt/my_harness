from my_harness.tools.calculator import calculate


def test_addition():
    assert calculate("10 + 20") == 30


def test_operator_precedence():
    assert calculate("10 + 20 * 3") == 70


def test_parentheses():
    assert calculate("(10 + 20) * 3") == 90


def test_power():
    assert calculate("2 ** 5") == 32
