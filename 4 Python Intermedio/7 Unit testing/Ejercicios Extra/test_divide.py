from divide import divide
import pytest

def test_divide_check_positive_numbers():
    number1 = 10
    number2 = 2
    result = divide (number1, number2)
    assert result == 5.0

def test_divide_check_ValueError_divider_equal_Zero():
    # AAA
    #Arrange
    number1 = 10
    number2 = 0
    #Act & Assert
    with pytest.raises(ValueError):
        divide(number1, number2)

def test_divide_check_ValueError_divider_equal_string():
    # AAA
    #Arrange
    number1 = 10
    number2 = "Hola"
    #Act & Assert
    with pytest.raises(TypeError):
        divide(number1, number2)