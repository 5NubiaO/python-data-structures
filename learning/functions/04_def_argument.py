#Practice Problem: Create a function show_employee() that accepts an employee’s name and salary. If the salary is not provided in the function call, the function should automatically assign a default value of 9000.

#Exercise Purpose: Default arguments are essential for creating APIs or functions where certain settings are “standard.” It allows the function to be called with less information, making the code cleaner and reducing errors when data is missing.

def show_employee(name, salary = 900):
    print("Name:",name, "Salary:",salary)

show_employee("Jason", 12000)
show_employee("Lucia")