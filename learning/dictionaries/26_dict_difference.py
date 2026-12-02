#Problem Statement: Write a Python program to find all keys that exist in the first dictionary but are absent from the second dictionary.

#Purpose: This exercise trains you to use set difference on dictionary views, a practical skill for detecting missing fields when comparing records, configuration files, or API payloads.

d1 = {'a':10, 'b':20,'c':30}
d2 = {'b':40,'d':15}


missing = d1.keys()-d2.keys()
print('keys from d1 not present in d2:',missing)