"""
Юнит-тесты для калькулятора обратной польской нотации.
Тестирует класс Calculator и его методы.
"""

import unittest
import sys
import os

# Добавляем путь к src для импорта модулей
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from calculator import Calculator
from constants import ERROR_MESSAGES


class TestCalculatorBasicOperations(unittest.TestCase):
    
    def setUp(self):
        self.calc = Calculator()
    
    def test_addition(self):
        print("\n~~~~~~~~~~ Тестирование операций калькулятора ~~~~~~~~~~")
        print("\n-------------- Тест сложения --------------")
        test_cases = [
            ("3 4 +", 7, "7"),
            ("5 2.5 +", 7.5, "7.5"),
            ("0 0 +", 0, "0")
        ]
        
        for expression, expected, description in test_cases:
            print(f"Пример: {expression} -> Ожидается: {expected}")
            result = self.calc.evaluate_expression(expression)
            if result == expected:
                print(f"ОТВЕТ: {description}")
            else:
                print(f"ОШИБКА: {description}, получено: {result}")
            self.assertEqual(result, expected, f"Ошибка в сложении: {expression}")
    
    def test_subtraction(self):
        print("\n-------------- Тест вычитания --------------")
        test_cases = [
            ("10 4 -", 6, "6"),
            ("5 2.5 -", 2.5, "2.5"),
            ("3 10 -", -7, "-7")
        ]
        
        for expression, expected, description in test_cases:
            print(f"Пример: {expression} -> Ожидается: {expected}")
            result = self.calc.evaluate_expression(expression)
            if result == expected:
                print(f"ОТВЕТ: {description}")
            else:
                print(f"ОШИБКА: {description}, получено: {result}")
            self.assertEqual(result, expected, f"Ошибка в вычитании: {expression}")
    
    def test_multiplication(self):
        print("\n-------------- Тест умножения --------------")
        test_cases = [
            ("3 4 *", 12, "12"),
            ("2.5 4 *", 10.0, "10.0"),
            ("0 5 *", 0, "0")
        ]
        
        for expression, expected, description in test_cases:
            print(f"Пример: {expression} -> Ожидается: {expected}")
            result = self.calc.evaluate_expression(expression)
            if result == expected:
                print(f"ОТВЕТ: {description}")
            else:
                print(f"ОШИБКА: {description}, получено: {result}")
            self.assertEqual(result, expected, f"Ошибка в умножении: {expression}")
    
    def test_division(self):
        print("\n-------------- Тест деления --------------")
        test_cases = [
            ("10 2 /", 5, "5"),
            ("5 2 /", 2.5, "2.5"),
            ("0 5 /", 0, "0")
        ]
        
        for expression, expected, description in test_cases:
            print(f"Пример: {expression} -> Ожидается: {expected}")
            result = self.calc.evaluate_expression(expression)
            if result == expected:
                print(f"ОТВЕТ: {description}")
            else:
                print(f"ОШИБКА: {description}, получено: {result}")
            self.assertEqual(result, expected, f"Ошибка в делении: {expression}")
    
    def test_exponentiation(self):
        print("\n-------------- Тест возведения в степень --------------")
        test_cases = [
            ("2 3 **", 8, "8"),
            ("4 0.5 **", 2.0, "2.0"),
            ("5 0 **", 1, "1")
        ]
        
        for expression, expected, description in test_cases:
            print(f"Пример: {expression} -> Ожидается: {expected}")
            result = self.calc.evaluate_expression(expression)
            if result == expected:
                print(f"ОТВЕТ: {description}")
            else:
                print(f"ОШИБКА: {description}, получено: {result}")
            self.assertEqual(result, expected, f"Ошибка в возведении в степень: {expression}")
    
    def test_integer_division(self):
        print("\n-------------- Тест целочисленного деления --------------")
        test_cases = [
            ("7 3 //", 2, "2"),
            ("10 2 //", 5, "5"),
            ("8 3 //", 2, "2")
        ]
        
        for expression, expected, description in test_cases:
            print(f"Пример: {expression} -> Ожидается: {expected}")
            result = self.calc.evaluate_expression(expression)
            if result == expected:
                print(f"ОТВЕТ: {description}")
            else:
                print(f"ОШИБКА: {description}, получено: {result}")
            self.assertEqual(result, expected, f"Ошибка в целочисленном делении: {expression}")
    
    def test_del(self):
        print("\n-------------- Тест остатка от деления --------------")
        test_cases = [
            ("7 3 %", 1, "1"),
            ("10 5 %", 0, "0"),
            ("8 3 %", 2, "2")
        ]
        
        for expression, expected, description in test_cases:
            print(f"Пример: {expression} -> Ожидается: {expected}")
            result = self.calc.evaluate_expression(expression)
            if result == expected:
                print(f"ОТВЕТ: {description}")
            else:
                print(f"ОШИБКА: {description}, получено: {result}")
            self.assertEqual(result, expected, f"Ошибка в операции остатка: {expression}")


class TestCalculatorComplexExpressions(unittest.TestCase):
    
    def setUp(self):
        self.calc = Calculator()
    
    def test_complex_expression_1(self):
        print("\n-------------- Тест сложного выражения 1 --------------")
        expression = "3 4 2 * +"
        expected = 11
        description = "11"
        
        print(f"Пример: {expression} -> Ожидается: {expected}")
        result = self.calc.evaluate_expression(expression)
        if result == expected:
            print(f"ОТВЕТ: {description}")
        else:
            print(f"ОШИБКА: {description}, получено: {result}")
        self.assertEqual(result, expected, f"Ошибка в сложном выражении 1: {expression}")
    
    def test_complex_expression_2(self):
        print("\n-------------- Тест сложного выражения 2 --------------")
        expression = "5 1 2 + 4 * + 3 -"
        expected = 14
        description = "14"
        
        print(f"Пример: {expression} -> Ожидается: {expected}")
        result = self.calc.evaluate_expression(expression)
        if result == expected:
            print(f"ОТВЕТ: {description}")
        else:
            print(f"ОШИБКА: {description}, получено: {result}")
        self.assertEqual(result, expected, f"Ошибка в сложном выражении 2: {expression}")
    
    def test_complex_expression_3(self):
        print("\n-------------- Тест сложного выражения 3 --------------")
        expression = "2 3 ** 4 5 * +"
        expected = 28
        description = "28"
        
        print(f"Пример: {expression} -> Ожидается: {expected}")
        result = self.calc.evaluate_expression(expression)
        if result == expected:
            print(f"ОТВЕТ: {description}")
        else:
            print(f"ОШИБКА: {description}, получено: {result}")
        self.assertEqual(result, expected, f"Ошибка в сложном выражении 3: {expression}")
    
    def test_expression_with_multiple_spaces(self):
        print("\n-------------- Тест выражений с пробелами --------------")
        test_cases = [
            ("  3   4   +  ", 7, "7 (с пробелами)"),
            ("5  2.5   *", 12.5, "12.5 (с пробелами)")
        ]
        
        for expression, expected, description in test_cases:
            print(f"Пример: '{expression}' -> Ожидается: {expected}")
            result = self.calc.evaluate_expression(expression)
            if result == expected:
                print(f"ОТВЕТ: {description}")
            else:
                print(f"ОШИБКА: {description}, получено: {result}")
            self.assertEqual(result, expected, f"Ошибка в выражении с пробелами: {expression}")


class TestCalculatorErrorHandling(unittest.TestCase):
    
    def setUp(self):
        self.calc = Calculator()
    
    def test_division_by_zero(self):
        print("~~~~~~~~~~ Тестирование обработки ошибок калькулятора ~~~~~~~~~~")
        print("\n-------------- Тест деления на ноль --------------")
        expression = "5 0 /"
        expected_error = ERROR_MESSAGES['DIVISION_BY_ZERO']
        
        print(f"Пример: {expression} -> Ожидается ошибка: {expected_error}")
        result = self.calc.evaluate_expression(expression)
        if result == expected_error:
            print(f"ИТОГ: Корректно обработано деление на ноль")
        else:
            print(f"ОШИБКА: Ожидалось '{expected_error}', получено '{result}'")
        self.assertEqual(result, expected_error, "Неверная обработка деления на ноль")
    
    def test_integer_division_by_zero(self):
        print("\n-------------- Тест целочисленного деления на ноль --------------")
        expression = "5 0 //"
        expected_error = ERROR_MESSAGES['DIVISION_BY_ZERO']
        
        print(f"Пример: {expression} -> Ожидается ошибка: {expected_error}")
        result = self.calc.evaluate_expression(expression)
        if result == expected_error:
            print(f"ИТОГ: Корректно обработано целочисленное деление на ноль")
        else:
            print(f"ОШИБКА: Ожидалось '{expected_error}', получено '{result}'")
        self.assertEqual(result, expected_error, "Неверная обработка целочисленного деления на ноль")
    
    def test_modulo_by_zero(self):
        print("\n-------------- Тест остатка от деления на ноль --------------")
        expression = "5 0 %"
        expected_error = ERROR_MESSAGES['DIVISION_BY_ZERO']
        
        print(f"Пример: {expression} -> Ожидается ошибка: {expected_error}")
        result = self.calc.evaluate_expression(expression)
        if result == expected_error:
            print(f"ИТОГ: Корректно обработано взятие остатка от деления на ноль")
        else:
            print(f"ОШИБКА: Ожидалось '{expected_error}', получено '{result}'")
        self.assertEqual(result, expected_error, "Неверная обработка остатка от деления на ноль")
    
    def test_insufficient_operands(self):
        print("\n-------------- Тест недостатка операндов --------------")
        expression = "5 +"
        expected_error = ERROR_MESSAGES['INSUFFICIENT_OPERANDS']
        
        print(f"Пример: {expression} -> Ожидается ошибка: {expected_error}")
        result = self.calc.evaluate_expression(expression)
        if result == expected_error:
            print(f"ИТОГ: Корректно обработан недостаток операндов")
        else:
            print(f"ОШИБКА: Ожидалось '{expected_error}', получено '{result}'")
        self.assertEqual(result, expected_error, "Неверная обработка недостатка операндов")
    
    def test_single_operand_with_operator(self):
        print("\n-------------- Тест одного операнда с оператором --------------")
        expression = "+"
        expected_error = ERROR_MESSAGES['INSUFFICIENT_OPERANDS']
        
        print(f"Пример: {expression} -> Ожидается ошибка: {expected_error}")
        result = self.calc.evaluate_expression(expression)
        if result == expected_error:
            print(f"ИТОГ: Корректно обработан один операнд с оператором")
        else:
            print(f"ОШИБКА: Ожидалось '{expected_error}', получено '{result}'")
        self.assertEqual(result, expected_error, "Неверная обработка одного операнда с оператором")
    
    def test_empty_expression(self):
        print("\n-------------- Тест пустого выражения --------------")
        expression = ""
        expected_error = ERROR_MESSAGES['INVALID_EXPRESSION']
        
        print(f"Пример: '{expression}' -> Ожидается ошибка: {expected_error}")
        result = self.calc.evaluate_expression(expression)
        if result == expected_error:
            print(f"ИТОГ: Корректно обработано пустое выражение")
        else:
            print(f"ОШИБКА: Ожидалось '{expected_error}', получено '{result}'")
        self.assertEqual(result, expected_error, "Неверная обработка пустого выражения")
    
    def test_only_operators(self):
        print("\n-------------- Тест только операторов --------------")
        expression = "+ - *"
        expected_error = ERROR_MESSAGES['INSUFFICIENT_OPERANDS']
        
        print(f"Пример: {expression} -> Ожидается ошибка: {expected_error}")
        result = self.calc.evaluate_expression(expression)
        if expected_error in result:
            print(f"ИТОГ: Корректно обработаны только операторы")
        else:
            print(f"ОШИБКА: Ожидалось '{expected_error}', получено '{result}'")
        self.assertIn(expected_error, result, "Неверная обработка выражения только с операторами")
    
    def test_invalid_token(self):
        print("\n-------------- Тест невалидного токена --------------")
        expression = "5 abc +"
        expected_error = ERROR_MESSAGES['INVALID_TOKEN']
        
        print(f"Пример: {expression} -> Ожидается ошибка содержащая: {expected_error}")
        result = self.calc.evaluate_expression(expression)
        if expected_error in result:
            print(f"ИТОГ: Корректно обработан невалидный токен 'abc'")
        else:
            print(f"ОШИБКА: Ожидалось '{expected_error}', получено '{result}'")
        self.assertIn(expected_error, result, "Неверная обработка невалидного токена")
    
    def test_invalid_operator(self):
        print("\n-------------- Тест неподдерживаемого оператора --------------")
        expression = "5 3 &"
        expected_error = ERROR_MESSAGES['INVALID_TOKEN']
        
        print(f"Пример: {expression} -> Ожидается ошибка содержащая: {expected_error}")
        result = self.calc.evaluate_expression(expression)
        if expected_error in result:
            print(f"ИТОГ: Корректно обработан неподдерживаемый оператор '&'")
        else:
            print(f"ОШИБКА: Ожидалось '{expected_error}', получено '{result}'")
        self.assertIn(expected_error, result, "Неверная обработка неподдерживаемого оператора")
    
    def test_invalid_expression_extra_numbers(self):
        print("\n-------------- Тест лишних чисел --------------")
        expression = "5 3 + 2"
        expected_error = ERROR_MESSAGES['INVALID_EXPRESSION']
        
        print(f"Пример: {expression} -> Ожидается ошибка: {expected_error}")
        result = self.calc.evaluate_expression(expression)
        if result == expected_error:
            print(f"ИТОГ: Корректно обработаны лишние числа в выражении")
        else:
            print(f"ОШИБКА: Ожидалось '{expected_error}', получено '{result}'")
        self.assertEqual(result, expected_error, "Неверная обработка выражения с лишними числами")
    
    def test_integer_only_operations_with_floats(self):
        print("\n-------------- Тест операций для целых с float --------------")
        test_cases = [
            ("5.5 2.2 //", ERROR_MESSAGES['INTEGER_REQUIRED'], "целочисленное деление с float"),
            ("5.5 2.2 %", ERROR_MESSAGES['INTEGER_REQUIRED'], "остаток от деления с float")
        ]
        
        for expression, expected_error, operation_type in test_cases:
            print(f"Пример: {expression} -> Ожидается ошибка: {expected_error}")
            result = self.calc.evaluate_expression(expression)
            if result == expected_error:
                print(f"ИТОГ: Корректно обработана операция {operation_type}")
            else:
                print(f"ОШИБКА: Ожидалось '{expected_error}', получено '{result}'")
            self.assertEqual(result, expected_error, f"Неверная обработка {operation_type}")


class TestCalculatorEdgeCases(unittest.TestCase):
    
    def setUp(self):
        self.calc = Calculator()
    
    def test_large_numbers(self):
        print("~~~~~~~~~~ Тестирование граничных случаев и особых условий ~~~~~~~~~~")
        print("\n-------------- Тест больших чисел --------------")
        test_cases = [
            ("1000000 2000000 +", 3000000, "3000000"),
            ("1000000 1000000 *", 1000000000000, "1000000000000")
        ]
        
        for expression, expected, description in test_cases:
            print(f"Пример: {expression} -> Ожидается: {expected}")
            result = self.calc.evaluate_expression(expression)
            if result == expected:
                print(f"ОТВЕТ: {description}")
            else:
                print(f"ОШИБКА: {description}, получено: {result}")
            self.assertEqual(result, expected, f"Ошибка с большими числами: {expression}")
    
    def test_negative_numbers(self):
        print("\n-------------- Тест отрицательных чисел --------------")
        test_cases = [
            ("-5 3 +", -2, "-2"),
            ("5 -3 *", -15, "-15"),
            ("-10 -2 /", 5, "5")
        ]
        
        for expression, expected, description in test_cases:
            print(f"Пример: {expression} -> Ожидается: {expected}")
            result = self.calc.evaluate_expression(expression)
            if result == expected:
                print(f"ОТВЕТ: {description}")
            else:
                print(f"ОШИБКА: {description}, получено: {result}")
            self.assertEqual(result, expected, f"Ошибка с отрицательными числами: {expression}")
    
    def test_decimal_numbers(self):
        print("\n-------------- Тест десятичных чисел --------------")
        test_cases = [
            ("2.5 1.5 +", 4.0, "4.0"),
            ("3.14 2 *", 6.28, "6.28"),
            ("10.5 2 /", 5.25, "5.25")
        ]
        
        for expression, expected, description in test_cases:
            print(f"Пример: {expression} -> Ожидается: {expected}")
            result = self.calc.evaluate_expression(expression)
            if result == expected:
                print(f"ОТВЕТ: {description}")
            else:
                print(f"ОШИБКА: {description}, получено: {result}")
            self.assertEqual(result, expected, f"Ошибка с десятичными числами: {expression}")
    
    def test_single_number(self):
        print("\n-------------- Тест одного числа --------------")
        test_cases = [
            ("42", 42, "42"),
            ("3.14", 3.14, "3.14")
        ]
        
        for expression, expected, description in test_cases:
            print(f"Пример: {expression} -> Ожидается: {expected}")
            result = self.calc.evaluate_expression(expression)
            if result == expected:
                print(f"ОТВЕТ: {description}")
            else:
                print(f"ОШИБКА: {description}, получено: {result}")
            self.assertEqual(result, expected, f"Ошибка с одним числом: {expression}")
    
    def test_multiple_spaces(self):
        print("\n-------------- Тест множественных пробелов --------------")
        expression = "   5     3    +   "
        expected = 8
        description = "8 (с множественными пробелами)"
        
        print(f"Пример: '{expression}' -> Ожидается: {expected}")
        result = self.calc.evaluate_expression(expression)
        if result == expected:
            print(f"ОТВЕТ: {description}")
        else:
            print(f"ОШИБКА: {description}, получено: {result}")
        self.assertEqual(result, expected, f"Ошибка с множественными пробелами: {expression}")


if __name__ == '__main__':
    print("ЗАПУСК ТЕСТОВ RPN КАЛЬКУЛЯТОРА")
    print("=" * 52)
    
    class CustomTestResult(unittest.TextTestResult):
        def startTest(self, test):
            pass
        
        def addSuccess(self, test):
            super().addSuccess(test)
    
    class CustomTestRunner(unittest.TextTestRunner):
        resultclass = CustomTestResult
    
    runner = CustomTestRunner(verbosity=0)
    unittest.main(testRunner=runner, verbosity=0)