

import pandas as pd
import numpy

temp = 0

def load_dataset(file_name: str) -> list[dict[str,str]]:
    x = pd.read_csv(file_name)
    student_grade_list = x.to_dict(orient='records')
    return student_grade_list

def calculate_statistics(StudentGradeList: list[dict[str,str]]) -> dict[str, int | float]: 
    y =  [
        int(record['grade'])
        for record in StudentGradeList
        if record.get("grade") is not None and record.get("grade") != ""
    ]
    if not y:
        return{
            "count": 0,
            "sum": 0,
            "average": 0.0,
            "max": 0,
            "min": 0,
        }
        
    total = sum(   y   )
    average = round(total / len(y), 2)
    return{
        "count": len(y),
        "sum": total,
        "average": average,
        "max": max(y),
        "min": min(y)
    }

def print_dataset(grades: dict[str, int | float]) -> None:
    print(f"Общее количество оценок: {grades['count']}. Общая сумма оценок: {grades['sum']}. Средняя оценка: {grades['average']}. Максимальный балл: {grades['max']}. Минимальный балл: {grades['min']}")

print_dataset(calculate_statistics(load_dataset("Dataset_students.csv")))
