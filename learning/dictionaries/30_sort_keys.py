#Problem Statement: Write a Python program to sort a dictionary by its keys and return the result as a new dictionary with items in ascending key order.

#Purpose: This exercise practises combining sorted() with dictionary construction, a technique useful when producing consistent output for logging, serialization, or display purposes.

data = {"banana": 3, "apple": 5, "cherry": 1, "date": 4}

print('key order:',{key: value for key,value in sorted(data.items())})

#also sort by values
sortedd = dict(sorted(data.items(), key=lambda item: item[1]))
print(sortedd)
