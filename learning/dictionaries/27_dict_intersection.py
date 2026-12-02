#Problem Statement: Write a Python program to create a new dictionary containing only the key-value pairs that are identical in both input dictionaries.

#Purpose: This exercise deepens your understanding of dictionary views and dictionary comprehensions, useful when reconciling two data sources and keeping only the entries they fully agree on.

d1 = {'a':1,'b':5,'c':70}
d2 = {'a':9,'b':10,'c':70}
exact_value = d1.items() & d2.items()

print(exact_value)