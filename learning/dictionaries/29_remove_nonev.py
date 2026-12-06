#Problem Statement: Write a Python program to remove all key-value pairs from a dictionary where the value is None.

#Purpose: This exercise practises filtering dictionaries with a comprehension, a pattern that appears frequently when cleaning up API responses, database records, or configuration objects that may contain missing fields.

data = {"name": "Alice", "age": None, "city": "Paris", "score": None}

print({key:value for key, value in data.items() if value is not None})