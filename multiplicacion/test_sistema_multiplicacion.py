import pytest

def multiplicar(a, b):
    return a * b

@pytest.mark.parametrize("a, b, esperado", [
    (3,  4,   12),
    (-2, 5,  -10),
    (0,  7,    0),
    (-3, -4,  12),
])
def test_multiplicar(a, b, esperado):
    assert multiplicar(a, b) == esperado