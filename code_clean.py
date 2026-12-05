"""Модуль чтения и статистического анализа результатов успеваемости."""

import pandas as pd


def load_dataset(file_name: str) -> list[dict[str,str]]:
    """Загружает записи из CSV-файла и возвращает список словарей.

    Args:
        file_path: Путь к входному файлу в формате CSV.

    Returns:
        Список записей, где каждая запись представлена словарём.
    """
    student_grade_dataset = pd.read_csv(file_name)
    student_grade_list = student_grade_dataset.to_dict(orient='records')
    return student_grade_list

def calculate_statistics(student_grade_list: list[dict[str,str]]) -> dict[str, int | float]:
    """Рассчитывает статистические метрики по полю grade с двумя намеренно добавленными.
    
    Args:
        student_grade_list: список словарей с данными по оценкам
    
    Returns:
        Список записей с вычисленными метриками count, sum, average, max, min.
    """
    scores =  [
        int(record['grade'])
        for record in student_grade_list
        if record.get("grade") is not None and record.get("grade") != ""
    ]
    if not scores:
        return{
            "count": 0,
            "sum": 0,
            "average": 0.0,
            "max": 0,
            "min": 0,
        }
        
    total = sum(scores)
    average = round(total / len(scores), 2)
    return{
        "count": len(scores),
        "sum": total,
        "average": average,
        "max": max(scores),
        "min": min(scores)
    }

def print_dataset(grades: dict[str, int | float]) -> None:
    """Выводит в консоль статистические метрики
    
    Args:
        grades: словарь со статистическими метриками и их значениями
    """
    print(f"Общее количество оценок: {grades['count']}")
    print(f"Общая сумма оценок: {grades['sum']}")
    print(f"Средняя оценка: {grades['average']}")
    print(f"Максимальный балл: {grades['max']}")
    print(f"Минимальный балл: {grades['min']}")
    
print_dataset(calculate_statistics(load_dataset("Dataset_students.csv")))
