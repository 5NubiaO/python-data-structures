#Practice Problem: Write a recursive function addition() that calculates the sum of numbers from 0 to 10. A recursive function is a function that calls itself to solve smaller instances of the same problem.
#Exercise Purpose: Recursion is a fundamental computer science concept used to solve complex problems by breaking them into simpler sub-problems. It is essential for understanding algorithms like tree traversals and sorting. This exercise focuses on the “Base Case” (when to stop) and the “Recursive Case” (how to progress).
def addition(n):
        if n == 0:
            return 0
        else:
            return n + addition(n - 1)
n = 10
result = addition(n)
print(f"The sum of numbers from 0 to {n} is: {result}")