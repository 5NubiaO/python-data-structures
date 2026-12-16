#Write a single dictionary comprehension that creates a dictionary where the keys are the grades and the values are lists of student names who got that grade.
students = [
    {"name": "Ana", "grade": 85},
    {"name": "Luis", "grade": 92},
    {"name": "Maria", "grade": 78},
    {"name": "Carlos", "grade": 92},
]
'''
data = {}
for i in students:
    keys = i.get('grade')
    values = i.get('name')
    #print(values, keys)
    data.setdefault(keys, []).append(values)

print(data)

def remove_duplicates(items):
    no = set(items)
    result = list(no)
    return result

print(remove_duplicates([1, 2, 2, 3, 1, 4]))
'''
data = {
    grade: [
        student.get('name')
        for student in students
        if student.get('grade') == grade
    ]
    for grade in {student.get('grade') for student in students}
}
print(data) 