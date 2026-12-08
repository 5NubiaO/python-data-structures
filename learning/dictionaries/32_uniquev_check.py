#Problem Statement: Write a Python program to check whether all values in a dictionary are distinct (i.e., no two keys share the same value).

#Purpose: This exercise helps you practice extracting dictionary values, understanding set properties, and comparing lengths to detect duplicates – a common pattern in data validation and integrity checks.

data = {"a": 1, "b": 2, "c": 3, "d": 3}

values = list(data.values()) #[1,2,3,4]
print(len(values))
print(len(set(values)))
unique = len(values) == len(set(values))

print("Are all values unique?",unique)