# Анализ эффективности сотрудников
Простой скрипт для анализа данных о производительности сотрудников из CSV файлов. Формирует отчет по средней эффективности по должностям.

## Возможности
- Чтение данных из нескольких `CSV` файлов

- Расчет средней эффективности по должностям

- Сортировка результатов по убыванию эффективности

- Форматированный вывод в консоль с использованием `tabulate`

- Обработка ошибок и некорректных данных

## Структура данных
`CSV` файлы должны содержать следующие колонки:

- `position` - должность сотрудника

- `performance` - эффективность (числовое значение)

Пример структуры `CSV`:
```
name,position,completed_tasks,performance,skills,team,experience_years
Alex Ivanov,Backend Developer,45,4.8,Python,API Team,5
Maria Petrova,Frontend Developer,38,4.7,React,Web Team,4
```
## Установка с Poetry
1. Клонирование репозитория
```
git clone https://github.com/karim-mir/Script-Workmate
```
2. Установка зависимостей
```
# Активируйте виртуальное окружение Poetry
poetry install
```
```
# Или установите вручную
poetry add tabulate
```
3. Активация виртуального окружения
```
# Активировать shell
poetry shell
```

## Использование
Базовый запуск:
```
# Из виртуального окружения
python main.py --files employees1.csv employees2.csv --report performance
```

Параметры:
- `--files` - список `CSV` файлов для анализа (минимум 1 файл)

- `--report` - название отчета (используется "performance")

Пример вывода:
```
    position               performance
--  -------------------  -------------
 1  Backend Developer             4.83
 2  DevOps Engineer               4.80
 3  Data Engineer                 4.70
 4  Fullstack Developer           4.70
 5  Frontend Developer            4.65
 6  Data Scientist                4.65
 7  Mobile Developer              4.60
 8  QA Engineer                   4.50
 ```
## Запуск тестов:
```
# Базовые тесты
poetry run pytest test_main.py

# Тесты с подробным выводом
poetry run pytest test_main.py -v

# Тесты с покрытием кода
poetry run pytest --cov=main test_main.py

# Подробный отчет о покрытии
poetry run pytest --cov=main --cov-report=html test_main.py
```

## Примечания
- Файлы должны находиться в папке data_csv/ или указываться с полным путем

- Для корректной работы необходим Python 3.8+

- Скрипт обрабатывает только числовые значения в колонке performance