#Problem Statement: Write a Python program to convert a list of key-value tuples into a dictionary without using any loops.

#Purpose: This exercise helps you practice using Python’s built-in dict() constructor to transform structured data directly into a dictionary, a common pattern in data wrangling and API response parsing.

pairs = [("name", "Alice"), ("age", 25), ("city", "Paris")]

dicti = dict(pairs)
print(dicti)