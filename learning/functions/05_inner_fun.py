#Practice Problem: Create an outer function that accepts two parameters, a and b. Inside, create an inner function that calculates the addition of a and b. The outer function should then add 5 to that sum and return the final result.

#Exercise Purpose: This introduces “Nested Functions” and “Encapsulation.” Inner functions are hidden from the global scope, meaning they can only be accessed by the outer function. This is the first step toward understanding Python Decorators and Closures.

def get_par (a,b):

    def inner(a,b):
        return a+b
    
    add = inner(a,b)
    return add+5
    

outer = get_par(5,10)
print(outer)    