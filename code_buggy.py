import pandas as pd


def load_dataset(file_name: str) -> list[dict[str,str]]:
    
    student_grade_dataset = pd.read_csv(file_name)
    student_grade_list = student_grade_dataset.to_dict(orient='records') # Ошибка №1, вместо списка словарей возваращает словарь
    return student_grade_list

def calculate_statistics(student_grade_list: list[dict[str,str]]) -> dict[str, int | float]:

    scores =  [
        str(record['grade']) # Ошибка №2, неправильный тип данных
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

    print(f"Общее количество оценок: {grades['count']}")
    print(f"Общая сумма оценок: {grades['sum']}")
    print(f"Средняя оценка: {grades['average']}")
    print(f"Максимальный балл: {grades['max']}")
    print(f"Минимальный балл: {grades['min']}")
    
print_dataset(calculate_statistics(load_dataset("Dataset_students.csv")))
