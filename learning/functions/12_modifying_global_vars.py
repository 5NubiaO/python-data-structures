#Practice Problem: Define a global variable global_var = 10. Write a function that successfully changes the value of this global variable to 20.
#Exercise Purpose: Normally, variables created inside a function are “Local”—they disappear when the function ends. To modify a variable that lives outside the function, you must use the global keyword. This exercise teaches you how to manage data persistence across different parts of your program.

global_var = 10
def var():
    global global_var
    global_var = 20

print(f"Initial: {global_var}")
var()
print(f"Modified:{global_var}")