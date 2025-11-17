groupmates = [
    {
        "name": "Иван",
        "surname": "Иванов",
        "exams": ["Информатика", "Математика", "Web"],
        "marks": [4, 3, 5]
    },
    {
        "name": "Иван",
        "surname": "Петров",
        "exams": ["История", "АиГ", "Математика"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Кирилл",
        "surname": "Смирнов",
        "exams": ["Философия", "ИС", "Математика"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Мария",
        "surname": "Макарова",
        "exams": ["Математика", "Физика", "Информатика"],
        "marks": [3, 4, 4]
    },
    {
        "name": "Анна",
        "surname": "Кузнецова",
        "exams": ["История", "Социология", "Право"],
        "marks": [5, 4, 5]
    },
    {
        "name": "Песков",
        "surname": "Дмитрий",
        "exams": ["Информатика", "Web", "КТП"],
        "marks": [2, 3, 3]
    },
    {
        "name": "Лариса",
        "surname": "Лебедева",
        "exams": ["Биология", "История", "ИС"],
        "marks": [4, 5, 4]
    }
]

def print_students(students):
    print(u"Имя".ljust(15), u"Фамилия".ljust(12), u"Экзамены".ljust(35), u"Оценки".ljust(20))
    for student in students:
        print(student["name"].ljust(15),
              student["surname"].ljust(12),
              str(student["exams"]).ljust(35),
              str(student["marks"]).ljust(20))

def filter_students_by_avg(students, min_avg):
    """Фильтрует студентов, у которых средний балл >= min_avg"""
    return [s for s in students if sum(s["marks"]) / len(s["marks"]) >= min_avg]

if __name__ == "__main__":
    print("Список всех студентов:")
    print_students(groupmates)

    try:
        threshold = float(input("\nВведите минимальный средний балл для фильтрации: "))
        filtered = filter_students_by_avg(groupmates, threshold)

        print(f"\nСтуденты со средним баллом >= {threshold}:")
        if filtered:
            print_students(filtered)
        else:
            print("Нет студентов, удовлетворяющих условию.")
    except ValueError:
        print("Ошибка: введите число.")
