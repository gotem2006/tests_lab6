"""Модульные тесты для калькулятора"""
import pytest
from calculator import Calculator

class TestCalculator:
    """Тесты для калькулятора"""
    @pytest.fixture
    def calc(self):
        """Фикстура для создания экземпляра калькулятора"""
        return Calculator()

    @pytest.mark.parametrize("a, b, expected", [
        (1, 2, 3),
        (0, 0, 0),
        (-1, 1, 0),
        (2.5, 3.5, 6.0),
        (-5, -3, -8),
        (0.5, 0.5, 1.0),
    ])
    def test_add(self, calc, a, b, expected):
        """Тестирование сложения"""
        assert calc.add(a, b) == expected, f"Ожидалось {expected}, получено {calc.add(a, b)}"

    @pytest.mark.parametrize("a, b, expected", [
        (6, 2, 3.0),
        (5, 2, 2.5),
        (-10, 2, -5.0),
        (0, 5, 0.0),
        (27, 3, 9.0),
        (0.5, 0.5, 1.0),
    ])
    def test_divide(self, calc, a, b, expected):
        """Тестирование деления"""
        assert calc.divide(a, b) == expected, f"Ожидалось {expected}, получено {calc.divide(a, b)}"

    def test_divide_by_zero_raises_exception(self, calc):
        """Тестирование деления на ноль"""
        with pytest.raises(ZeroDivisionError, match="Деление на 0 запрещено!"):
            calc.divide(10, 0)

    @pytest.mark.parametrize("n, expected", [
        (2, True),
        (3, True),
        (4, False),
        (17, True),
        (25, False),
        (1, False),
        (0, False),
        (-5, False),
        (29, True),
        (100, False),
    ])
    def test_is_prime_number(self, calc, n, expected):
        """Тестирование проверки числа на простоту"""
        assert calc.is_prime_number(n) == expected, f"Ожидалось {expected}, получено {calc.is_prime_number(n)}"

