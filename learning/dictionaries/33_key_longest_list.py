#Problem Statement: Write a Python program to find the key in a dictionary whose associated list value has the greatest number of elements.

#Purpose: This exercise helps you practice using max() with a custom key on dictionary items, working with list values, and extracting meaningful information from nested data structures – patterns common in analytics and data aggregation.

data = {"fruits": ["apple", "banana", "cherry"], "vegs": ["carrot"], "grains": ["rice", "wheat"]}

maxim = max(data.items(), key=lambda item: len(item[1]))[0]
print(maxim)