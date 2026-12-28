#Practice Problem: Create a function that generates a list of all even numbers between 4 and 30.
#Exercise Purpose: This exercise teaches the use of the range() function and how to convert range objects into lists. Understanding how to generate sequences of data is vital for data processing and automated loops.
import timeit
'''
def even():
    result = []
    for i in range(4,31):
        if i %2 ==0:
            result.append(i)
    return result

print(even())
'''

def even2():
    return list(range(4,31,2))

print(even2())

#print(timeit.timeit(even, number=100000))
print(timeit.timeit(even2, number=100000))

#For this one i tried basic logic and also the built in tool and tested the time execution of each.
#The second one is faster.