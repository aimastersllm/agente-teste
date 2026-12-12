import pytest
from calculadora import somar

def test_somar():
    """Teste para a função somar."""
    assert somar(2, 3) == 5
    assert somar(-1, 1) == 0
    assert somar(0, 0) == 0
    assert somar(1.5, 2.5) == 4.0

def test_somar_negativos():
    """Teste para a função somar com números negativos."""
    assert somar(-2, -3) == -5