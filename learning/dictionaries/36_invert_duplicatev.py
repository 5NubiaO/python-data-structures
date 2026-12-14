#Problem Statement: Write a Python program to invert a dictionary where multiple keys may share the same value. Instead of overwriting, group all original keys that map to the same value into a list under that value as the new key.
#Purpose: This exercise helps you practice handling collisions during dictionary inversion, using setdefault() or defaultdict, and building grouped structures from flat data – a pattern common in indexing, tagging systems, and reverse lookups.
original = {"a": 1, "b": 2, "c": 1, "d": 3, "e": 2}

revers = {}
for keys, values in original.items():
    revers.setdefault(values,[]).append(keys)
print(revers)    
    
