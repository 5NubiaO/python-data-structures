#Practice Problem: Create a function that takes a list of numbers as input and returns the largest item from that list without using the built-in max() function (to practice manual logic).
#Exercise Purpose: Finding a maximum value is one of the most common tasks in programming (e.g., finding the highest price, the top score, or the oldest record). Implementing this manually builds an understanding of “Accumulator Patterns”—keeping track of a state while iterating through data.
def largest(x):
    maxim = x[0]
    for i in x:
        if i > maxim:
            maxim = i
    return maxim

print(largest([4, 6, 8, 24, 12, 2]))