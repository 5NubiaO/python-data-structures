#Problem Statement: Write a Python program to identify all keys that are present in both of two given dictionaries.

#Purpose: This exercise builds your understanding of dictionary views and set operations, which are widely used when comparing datasets, merging configurations, or validating overlapping fields.

d1 = {"a": 1, "b": 2, "c": 3}
d2 = {"b": 20, "c": 30, "d": 40}

common = d1.keys() & d2.keys()
print('Common keys: ',common)