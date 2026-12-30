#Practice Problem: Write a recursive function to calculate the factorial of a non-negative integer.
#Exercise Purpose: Factorials (5! = 5 * 4 * 3 * 2 * 1) are the textbook example of recursion. This exercise reinforces the concept of a “Base Case” (stopping at 1) to prevent the function from running forever and crashing the memory stack.

def factorial(number):
    if number <= 1:
        return 1
    else:
        return number* factorial(number-1)
number = 5
print(f"The factorial of {number} is {factorial(number)}")