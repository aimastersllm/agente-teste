import pytest
from calculadora import somar, subtrair

def test_somar():
    """Teste para a função somar."""
    assert somar(2, 3) == 5
    assert somar(-1, 1) == 0
    assert somar(0, 0) == 0
    assert somar(1.5, 2.5) == 4.0

def test_somar_negativos():
    """Teste para a função somar com números negativos."""
    assert somar(-2, -3) == -5

def test_subtrair():
    """Teste para a função subtrair."""
    assert subtrair(5, 3) == 2
    assert subtrair(3, 5) == -2
    assert subtrair(-1, 1) == -2
    assert subtrair(1, -1) == 2
    assert subtrair(0, 0) == 0
    assert subtrair(1.5, 0.5) == 1.0

def test_subtrair_negativos():
    """Teste para a função subtrair com números negativos."""
    assert subtrair(-2, -3) == 1
    assert subtrair(-5, -2) == -3