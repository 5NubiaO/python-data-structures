#Problem Statement: Write a Python program to invert a dictionary by swapping its keys and values, so each original value becomes a key and each original key becomes the corresponding value.
#Purpose: This exercise helps you practice dictionary comprehensions, understanding key uniqueness constraints, and transforming data structures – a technique used in reverse lookups, encoding/decoding maps, and symbol tables.

original = {"a": 1, "b": 2, "c": 3}

print({value:key for key,value in original.items()})
