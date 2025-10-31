"""Калькулятор"""
class Calculator:
    """Класс калькулятора"""
    def add(self, a: float, b: float) -> float:
        """Сложение двух чисел"""
        return a + b

    def divide(self, a: float, b: float) -> float:
        """Деление"""
        if b == 0:
            raise ZeroDivisionError("Деление на 0 запрещено!")
        return a / b

    def is_prime_number(self, n: int) -> bool:
        """Проверяет, является ли число простым"""
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        for i in range(3, int(n**0.5) + 1, 2):
            if n % i == 0:
                return False
        return True
    