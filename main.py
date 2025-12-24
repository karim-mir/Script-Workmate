import argparse
import csv
import os
import sys

from tabulate import tabulate


def find_file(file_name):
    """Ищет файлы в директории data_csv/"""
    data_csv_path = os.path.join("data_csv", file_name)
    return data_csv_path if os.path.exists(data_csv_path) else None


def main(files, report):
    """Основная логика скрипта"""
    # Проверка на наличие файлов в директории
    found_files = []
    for file_arg in files:
        actual_path = find_file(file_arg)
        if actual_path:
            found_files.append(actual_path)
        else:
            print(f"Ошибка: файл '{file_arg}' не найден в директории data_csv/")
            sys.exit(1)

    print(f"Найдены файлы: {[os.path.basename(f) for f in found_files]}")
    print(f"Будет создан отчет: {report}")

    # Обработка файлов из директории
    position_stats = {}

    for file_path in found_files:
        with open(file_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                position = row.get("position")
                performance_str = row.get("performance")

                try:
                    performance_float = float(performance_str)
                except (ValueError, TypeError):
                    print(f"Некорректная запись performance '{performance_str}'")
                    continue

                if position not in position_stats:
                    position_stats[position] = {"total": 0.0, "count": 0}

                position_stats[position]["total"] += performance_float
                position_stats[position]["count"] += 1

    # Рассчитываем среднее значение
    averages = []

    for pos, stats in position_stats.items():
        if stats["count"] > 0:
            avg = stats["total"] / stats["count"]
            avg_formatted = f"{avg:.2f}"
            averages.append((pos, avg_formatted))

    averages.sort(key=lambda x: float(x[1]), reverse=True)

    # Подготовка для вывода таблицы в консоль
    table_data = []
    for i, (position, avg) in enumerate(averages, 1):
        table_data.append([i, position, avg])

    headers = ["", "position", "performance"]
    print(tabulate(table_data, headers=headers, tablefmt="simple", floatfmt=".2f"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Анализ эффективности сотрудников")
    parser.add_argument(
        "--files", nargs="+", required=True, help="Список .csv файлов для анализа"
    )
    parser.add_argument("--report", type=str, required=True, help="Название отчета")

    args = parser.parse_args()
    main(args.files, args.report)
