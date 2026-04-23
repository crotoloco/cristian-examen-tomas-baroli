import pytest

def dividir(a, b):
    return a / b

@pytest.mark.parametrize("a, b, esperado", [
    (10, 2,  5.0),
    (9,  3,  3.0),
    (-6, 2, -3.0),
])
def test_dividir(a, b, esperado):
    assert dividir(a, b) == esperado

def test_dividir_por_cero():
    with pytest.raises(ZeroDivisionError):
        dividir(10, 0)