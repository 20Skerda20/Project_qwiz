from models import QuizQuestion

quiz_data = [
    QuizQuestion(
        question='Что такое Python?',
        options=['Язык программирования', 'Тип данных', 'Музыкальный инструмент', 'Змея на английском'],
        correct_option=0
    ),
    QuizQuestion(
        question='Какой тип данных используется для хранения целых чисел?',
        options=['int', 'float', 'str', 'natural'],
        correct_option=0
    ),QuizQuestion(
        question='Как создать пустой список в Python?',
        options=['list() или []', '{}', '()', 'set()'],
        correct_option=0
    ),
    QuizQuestion(
        question='Что выведет код: print(2 ** 3)?',
        options=['8', '6', '9', '23'],
        correct_option=0
    ),
    QuizQuestion(
        question='Какой оператор используется для целочисленного деления?',
        options=['//', '/', '%', '**'],
        correct_option=0
    ),
    QuizQuestion(
        question='Что такое "list comprehension"?',
        options=['Краткий способ создания списков', 'Метод сортировки списков', 'Функция для фильтрации', 'Тип данных'],
        correct_option=0
    ),
    QuizQuestion(
        question='Как проверить тип переменной?',
        options=['type()', 'check()', 'typeof()', 'var_type()'],
        correct_option=0
    ),
    QuizQuestion(
        question='Что делает метод append() у списков?',
        options=['Добавляет элемент в конец', 'Удаляет последний элемент', 'Сортирует список', 'Очищает список'],
        correct_option=0
    ),
    QuizQuestion(
        question='Как объявить кортеж (tuple)?',
        options=['()', '[]', '{}', '<>'],
        correct_option=0
    ),
    QuizQuestion(
        question='Что такое PEP 8?',
        options=['Руководство по стилю кода Python', 'Новая версия Python', 'Библиотека для веб-разработки', 'Система управления пакетами'],
        correct_option=0
    ),
    QuizQuestion(
        question='Как импортировать модуль math?',
        options=['import math', 'include math', 'require math', 'using math'],
        correct_option=0
    ),
    QuizQuestion(
        question='Что выведет: print("Hello" + "World")?',
        options=['HelloWorld', 'Hello World', 'Error', 'Hello+World'],
        correct_option=0
    ),
    QuizQuestion(
        question='Какой символ используется для комментариев?',
        options=['#', '//', '/*', '--'],
        correct_option=0
    )
]