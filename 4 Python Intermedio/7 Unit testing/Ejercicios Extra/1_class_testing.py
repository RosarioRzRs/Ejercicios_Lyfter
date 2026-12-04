# Cree una clase de pruebas que contenga al menos 3 funciones que operen con 
# números (como suma, promedio, conversión, etc.) y escriba:
# Un caso con números positivos
# Un caso con números negativos
# Un caso con ceros


import unittest

def add_two_number(a,b):
    return a+b


def average_list_of_numbers(list_of_numbers):
    if sum(list_of_numbers) == 0:
        return False
    if len(list_of_numbers) > 0:
        return sum(list_of_numbers)/len(list_of_numbers)
    return False


def conversion_a_number_to_negative_number(a):
    if a > 0:
        return -1 * a
    return a



class TestNumberMethods(unittest.TestCase):
    def test_positivenumber(self):
        self.assertEqual(add_two_number(2,3), 5)
        
    def test_negativenumber(self):
        self.assertEqual(conversion_a_number_to_negative_number(3), -3)

    def test_zeros(self):
            self.assertEqual(average_list_of_numbers([10,8,7,9]), 8.5)
            self.assertFalse(average_list_of_numbers([-5,5]))
            self.assertFalse(average_list_of_numbers([]))
            self.assertFalse(average_list_of_numbers([0]))

if __name__ == '__main__':
    unittest.main()