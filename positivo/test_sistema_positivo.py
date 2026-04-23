import pytest
from sistema import *

@pytest.mark.parametrize("n, esperado", [
    (5,   True),   # positivo
    (-3,  False),  # negativo
    (0,   False),  # cero
    (100, True),   # positivo grande
])
def test_es_positivo(n, esperado):
    assert es_positivo(n) == esperado
