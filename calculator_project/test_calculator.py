"""
Unit tests for calculator module.
"""

import pytest
from calculator import add, subtract, multiply, divide, square_root


class TestCalculator:
    """Test cases for calculator functions."""

    def test_add(self):
        """Test addition function."""
        assert add(2, 3) == 5
        assert add(-1, 1) == 0
        assert add(0, 0) == 0
        assert add(2.5, 1.5) == 4.0

    def test_subtract(self):
        """Test subtraction function."""
        assert subtract(5, 3) == 2
        assert subtract(10, 4) == 6
        assert subtract(0, 5) == -5
        assert subtract(5.5, 2.2) == 3.3

    def test_multiply(self):
        """Test multiplication function."""
        assert multiply(2, 3) == 6
        assert multiply(-2, 3) == -6
        assert multiply(0, 5) == 0
        assert multiply(2.5, 2) == 5.0

    def test_divide(self):
        """Test division function."""
        assert divide(10, 2) == 5.0
        assert divide(5, 2) == 2.5
        assert divide(0, 5) == 0.0

    def test_divide_by_zero(self):
        """Test division by zero handling."""
        result = divide(5, 0)
        assert "Error: Division by zero" in result

    def test_square_root(self):
        """Test square root function."""
        assert square_root(9) == 3.0
        assert square_root(16) == 4.0
        assert square_root(0) == 0.0
        assert round(square_root(2), 2) == 1.41

    def test_square_root_negative(self):
        """Test square root with negative number."""
        result = square_root(-4)
        assert "Error: Negative number" in result

    def test_edge_cases(self):
        """Test edge cases."""
        # Большие числа
        assert add(1e6, 1e6) == 2e6
        assert multiply(1e6, 1e6) == 1e12

        # Очень маленькие числа
        assert add(1e-10, 1e-10) == 2e-10

        # Проверка типов
        with pytest.raises(TypeError):
            add("2", 3)  # Должно вызвать ошибку типа

    @pytest.mark.parametrize("a,b,expected", [
        (2, 3, 5),
        (-2, -3, -5),
        (2, -3, -1),
        (0, 5, 5),
        (2.5, 3.5, 6.0)
    ])
    def test_add_parametrized(self, a, b, expected):
        """Parametrized test for addition."""
        assert add(a, b) == expected


if __name__ == "__main__":
    pytest.main(["-v", "--cov=calculator"])
