"""
Модуль с константами для калькулятора обратной польской нотации (RPN).
Содержит поддерживаемые операторы, типы токенов и сообщения об ошибках.
"""

SUPPORTED_OPERATORS = {
    '+': lambda a, b: a + b,      # Сложение
    '-': lambda a, b: a - b,      # Вычитание
    '*': lambda a, b: a * b,      # Умножение
    '/': lambda a, b: a / b,      # Деление
    '**': lambda a, b: a ** b,    # Возведение в степень
    '//': lambda a, b: a // b,    # Целочисленное деление
    '%': lambda a, b: a % b       # Остаток от деления
}

TOKEN_TYPES = {
    'NUMBER': 'NUMBER',           # Числовой токен
    'OPERATOR': 'OPERATOR',       # Оператор
    'UNARY_OPERATOR': 'UNARY_OPERATOR',  # Унарный оператор
    'LEFT_PAREN': 'LEFT_PAREN',   # Левая скобка
    'RIGHT_PAREN': 'RIGHT_PAREN', # Правая скобка
    'SPACE': 'SPACE'              # Пробел (разделитель)
}

ERROR_MESSAGES = {
    'DIVISION_BY_ZERO': 'Ты нормальный???? А ниче тот факт, что на нуль делить нельзя?????',
    'INVALID_EXPRESSION': 'Ошибка: Неверное выражение',
    'INVALID_OPERATOR': 'Ошибка: Неподдерживаемый оператор',
    'INTEGER_REQUIRED': 'Ошибка: Для этой операции требуются целые числа',
    'INSUFFICIENT_OPERANDS': 'Ошибка: Недостаточно операндов для операции',
    'UNMATCHED_PARENTHESES': 'Ошибка: Несбалансированные скобки',
    'INVALID_TOKEN': 'Ошибка: Недопустимый токен в выражении',
    'EMPTY_PARENTHESES': 'Ошибка: Пустые скобки',
    'INVALID_RPN_WITH_PARENTHESES': 'Ошибка: Некорректное использование скобок в RPN'
}

RPN_RAZDELITEL = ' '

RPN_STACK_MIN_SIZE = 2

INTEGER_ONLY_OPERATORS = {'//', '%'}