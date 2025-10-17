# tests/test_calculator.py
import sys
import os
from pathlib import Path

# Agregar el directorio src al path de Python
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.calculator import Calculator
import pytest

class TestCalculator:

    def setup_method(self):
        self.calc = Calculator()

    # Tests para sumar
    def test_sumar(self):
        assert self.calc.sumar(2, 3) == 5
        assert self.calc.sumar(-1, 1) == 0

    # Tests para restar
    def test_restar(self):
        assert self.calc.restar(5, 3) == 2
        assert self.calc.restar(0, 5) == -5

    # Tests para multiplicar
    def test_multiplicar(self):
        assert self.calc.multiplicar(3, 4) == 12
        assert self.calc.multiplicar(-2, 5) == -10

    # Tests para dividir
    def test_dividir(self):
        assert self.calc.dividir(10, 2) == 5

    def test_dividir_por_cero(self):
        with pytest.raises(ValueError, match="No se puede dividir por cero"):
            self.calc.dividir(10, 0)

    # Tests para potencia - PARA 100% COVERAGE
    def test_potencia_positiva(self):
        assert self.calc.potencia(2, 3) == 8
        assert self.calc.potencia(5, 2) == 25

    def test_potencia_negativa(self):
        assert self.calc.potencia(2, -1) == 0.5

    def test_potencia_base_cero(self):
        assert self.calc.potencia(0, 5) == 0

    def test_potencia_base_uno(self):
        assert self.calc.potencia(1, 5) == 1