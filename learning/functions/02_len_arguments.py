#Practice Problem: Create a function func1() such that it can accept a variable number of arguments and print all of them. Whether you pass two numbers or five, the function should handle them all without error.
#Exercise Purpose: In real-world programming (like logging or mathematical operations), you often don’t know how many inputs a user will provide. Using *args allows your function to be flexible and “future-proof.”
def func1 (*args):
    print("Print the values: ")
    for i in args:
        print(i)

func1(20, 40, 60)
func1(80, 100)
