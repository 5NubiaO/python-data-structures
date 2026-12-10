#Problem Statement: Write a Python program to convert a nested dictionary into a formatted JSON string with readable indentation.
#Purpose: This exercise helps you practice using Python’s built-in json module, serializing complex data structures, and controlling output formatting – skills essential for APIs, configuration files, and data interchange between systems.
import json
person = {"name": "Alice", "age": 30, "address": {"city": "Mumbai", "pin": "400001"}}
jake = json.dumps(person, indent=4)

print(person)
print(jake)