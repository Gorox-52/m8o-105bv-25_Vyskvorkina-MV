"""
Модуль калькулятора обратной польской нотации (RPN) с поддержкой группировки скобками.
Содержит класс Calculator с основной логикой вычислений.
"""

from typing import Union
from constants import *


class Calculator:
    """Калькулятор для вычисления выражений в обратной польской нотации."""

    def evaluate_expression(self, expression: str) -> Union[float, str]:
        """
        Вычисляет выражение в обратной польской нотации.

        Args:
            expression (str): Выражение в RPN формате

        Returns:
            Union[float, str]: Результат вычисления или сообщение об ошибке
        """
        if '(' in expression or ')' in expression:
            return self._evaluate_rpn_with_parentheses(expression)
        else:
            return self._evaluate_simple_rpn(expression)

    def _evaluate_simple_rpn(self, expression: str) -> Union[float, str]:
        stack: list[float] = []
        tokens = expression.strip().split(RPN_RAZDELITEL)

        for token in tokens:
            if not token:
                continue

            if self._is_number(token):
                stack.append(float(token))
            elif token in SUPPORTED_OPERATORS:
                if len(stack) < RPN_STACK_MIN_SIZE:
                    return ERROR_MESSAGES['INSUFFICIENT_OPERANDS']

                try:
                    result = self._perform_operation(token, stack)
                    stack.append(result)
                except (ValueError, ZeroDivisionError) as error:
                    return self._handle_operation_error(token, error)
            else:
                return f"{ERROR_MESSAGES['INVALID_TOKEN']}: '{token}'"

        if len(stack) != 1:
            return ERROR_MESSAGES['INVALID_EXPRESSION']

        return stack[0]

    def _evaluate_rpn_with_parentheses(self, expression: str) -> Union[float, str]:
        """
        Вычисляет RPN выражение со скобками используя рекурсивный подход.

        Args:
            expression (str): RPN выражение со скобками

        Returns:
            Union[float, str]: Результат вычисления или сообщение об ошибке
        """
        try:
            if not self._check_parentheses_balance(expression):
                return ERROR_MESSAGES['UNMATCHED_PARENTHESES']
            result, remaining_tokens = self._process_tokens_with_parentheses(expression)
            if remaining_tokens:
                return ERROR_MESSAGES['INVALID_EXPRESSION']
            return result

        except (ValueError, ZeroDivisionError) as error:
            return str(error)

    def _check_parentheses_balance(self, expression: str) -> bool:
        """
        Проверяет сбалансированность скобок в выражении.

        Args:
            expression (str): Выражение для проверки

        Returns:
            bool: True если скобки сбалансированы, иначе False
        """
        balance = 0
        for char in expression:
            if char == '(':
                balance += 1
            elif char == ')':
                balance -= 1
                if balance < 0:
                    return False
        return balance == 0

    def _process_tokens_with_parentheses(self, expression: str) -> tuple[float, list[str]]:
        """
        Рекурсивно обрабатывает токены выражения со скобками.

        Args:
            expression (str): RPN выражение со скобками

        Returns:
            Tuple[float, List[str]]: Результат вычисления и оставшиеся токены

        Raises:
            ValueError: При ошибках в выражении
        """
        tokens = expression.strip().split(RPN_RAZDELITEL)
        return self._process_tokens_recursive(tokens)

    def _process_tokens_recursive(self, tokens: list[str]) -> tuple[float, list[str]]:
        """
        Рекурсивно обрабатывает список токенов, учитывая скобки.

        Args:
            tokens (List[str]): Список токенов для обработки

        Returns:
            Tuple[float, List[str]]: Результат вычисления и оставшиеся токены
        """
        stack = []
        while tokens:
            token = tokens.pop(0)
            if not token:
                continue
            if token == '(':
                sub_result, remaining_tokens = self._process_tokens_recursive(tokens)
                stack.append(sub_result)
                tokens = remaining_tokens
            elif token == ')':
                break
            elif self._is_number(token):
                stack.append(float(token))
            elif token in SUPPORTED_OPERATORS:
                if len(stack) < RPN_STACK_MIN_SIZE:
                    raise ValueError(ERROR_MESSAGES['INSUFFICIENT_OPERANDS'])
                result = self._perform_operation(token, stack)
                stack.append(result)
            else:
                raise ValueError(f"{ERROR_MESSAGES['INVALID_TOKEN']}: '{token}'")

        if len(stack) == 0:
            raise ValueError(ERROR_MESSAGES['EMPTY_PARENTHESES'])
        elif len(stack) > 1:
            raise ValueError(ERROR_MESSAGES['INVALID_EXPRESSION'])
        return stack[0], tokens

    def _is_number(self, token: str) -> bool:
        """
        Проверяет, является ли токен валидным числом.

        Args:
            token (str): Токен для проверки

        Returns:
            bool: True если токен является числом, иначе False
        """
        try:
            float(token)
            return True
        except ValueError:
            return False

    def _perform_operation(self, operator: str, stack: list[float]) -> float:
        """
        Выполняет математическую операцию над операндами из стека.

        Args:
            operator (str): Оператор для применения
            stack (List[float]): Стек с операндами

        Returns:
            float: Результат операции

        Raises:
            ZeroDivisionError: При делении на ноль
            ValueError: При операции с нецелыми числами для // или %
        """
        second_operand = stack.pop()
        first_operand = stack.pop()

        if operator in INTEGER_ONLY_OPERATORS:
            if not first_operand.is_integer() or not second_operand.is_integer():
                raise ValueError(ERROR_MESSAGES['INTEGER_REQUIRED'])
            first_operand, second_operand = int(first_operand), int(second_operand)

        if operator == '/' and second_operand == 0:
            raise ZeroDivisionError(ERROR_MESSAGES['DIVISION_BY_ZERO'])

        return SUPPORTED_OPERATORS[operator](first_operand, second_operand)

    def _handle_operation_error(self, operator: str, error: Exception) -> str:
        """
        Обрабатывает ошибки операций и возвращает соответствующее сообщение.

        Args:
            operator (str): Оператор, вызвавший ошибку
            error (Exception): Возникшее исключение

        Returns:
            str: Форматированное сообщение об ошибке
        """
        if isinstance(error, ZeroDivisionError):
            return ERROR_MESSAGES['DIVISION_BY_ZERO']
        elif isinstance(error, ValueError):
            return str(error)
        else:
            return f"{ERROR_MESSAGES['INVALID_OPERATOR']}: '{operator}'"

    def format_result(self, result: Union[float, str]) -> str:
        """
        Форматирует результат вычислений для отображения.

        Args:
            result (Union[float, str]): Результат вычисления или сообщение об ошибке

        Returns:
            str: Отформатированная строка результата
        """
        if isinstance(result, str):
            return result

        if result.is_integer():
            return str(int(result))
        else:
            return str(result)
