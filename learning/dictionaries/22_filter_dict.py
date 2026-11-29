#Problem Statement: Write a Python program to create a new dictionary containing only the key-value pairs from an existing dictionary where the value meets a specified condition.

#Purpose: Filtering dictionaries by value is a common data-cleaning and reporting operation. for example, keeping only high-scoring entries, retaining active records, or isolating items above a threshold before further processing.

scores = {"Alice": 82, "Bob": 45, "Carol": 91, "Dave": 58, "Eve": 73, "Allen": 100}

hig6 = {}
for i in scores:
    if scores[i] > 60:
       hig6.setdefault(i,scores[i])
print(hig6)       