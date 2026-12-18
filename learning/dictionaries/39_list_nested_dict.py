'''
Write a program that:
1. Creates a list containing the names of students who passed (grade greater than or equal to 70).
2. Creates another list containing the names of students who failed.
3. Calculates the average grade of all students.
4. Finds the student with the highest grade.
5. Prints all the results clearly.
'''
students = [
    {"name": "Ana", "grade": 95},
    {"name": "Luis", "grade": 62},
    {"name": "Maria", "grade": 98},
    {"name": "Pedro", "grade": 70},
    {"name": "Sofia", "grade": 55},
    {"name": "Carlos", "grade": 90}
]

passed = []
failed = []
allgrades = []
for student in students:
    grade = student.get('grade')
    allgrades.append(grade)
    if grade>= 70:
        passed.append(student.get('name'))
    else:
        failed.append(student.get('name'))
  
avarage = sum(allgrades)/len(allgrades)
highest = max(students, key= lambda student: student.get('grade'))
print("This students passed:",passed)
print('This students failed:',failed)
print('Avarage of all students:',avarage)
print(f"The best student was:",highest.get('name'), 'with',highest.get('grade'))
