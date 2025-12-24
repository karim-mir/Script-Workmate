import os
import sys
import tempfile
from unittest.mock import patch

from main import find_file, main

sys.path.insert(0, os.path.dirname(__file__))


def test_find_file_exists():
    """Тест функции find_file, когда файл существует"""

    os.makedirs("data_csv", exist_ok=True)

    test_filename = "test_find.csv"
    test_filepath = os.path.join("data_csv", test_filename)

    with open(test_filepath, "w") as f:
        f.write("name,position,performance\ntest,Test,5.0")

    try:
        result = find_file(test_filename)
        assert result == test_filepath
    finally:
        if os.path.exists(test_filepath):
            os.remove(test_filepath)
        if os.path.exists("data_csv") and not os.listdir("data_csv"):
            os.rmdir("data_csv")


def test_find_file_not_exists():
    """Тест функции find_file, когда файл не существует"""
    result = find_file("this_file_does_not_exist.csv")
    assert result is None


def test_main_successful_execution():
    """Тест успешного выполнения main функции"""
    # Создаем временные CSV файлы
    csv1_content = """name,position,completed_tasks,performance,skills,team,experience_years
    Alex Ivanov,Backend Developer,45,4.8,Python,API Team,5
    Maria Petrova,Frontend Developer,38,4.7,React,Web Team,4"""

    csv2_content = """name,position,completed_tasks,performance,skills,team,experience_years
    John Smith,Data Scientist,29,4.6,Python,AI Team,3
    Anna Lee,DevOps Engineer,52,4.9,AWS,Infra Team,6"""

    # Создаем временные файлы
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".csv", delete=False, encoding="utf-8"
    ) as f1:
        f1.write(csv1_content)
        file1_path = f1.name

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".csv", delete=False, encoding="utf-8"
    ) as f2:
        f2.write(csv2_content)
        file2_path = f2.name

    try:
        with patch("main.find_file") as mock_find:

            def side_effect(filename):
                if filename == "file1.csv":
                    return file1_path
                elif filename == "file2.csv":
                    return file2_path
                return None

            mock_find.side_effect = side_effect

            import io
            from contextlib import redirect_stdout

            output = io.StringIO()
            with redirect_stdout(output):
                main(["file1.csv", "file2.csv"], "performance")

            result = output.getvalue()

            assert "Найдены файлы:" in result
            assert "Будет создан отчет: performance" in result
            assert "position" in result
            assert "performance" in result
            assert "Backend Developer" in result or "DevOps Engineer" in result

    finally:
        os.unlink(file1_path)
        os.unlink(file2_path)
