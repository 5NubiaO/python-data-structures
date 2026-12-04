#Problem Statement: Write a Python program to count the frequency of each word in a string, treating words case-insensitively so that “The” and “the” are counted as the same word.

#Purpose: This exercise practises string normalization, splitting, and dictionary-based frequency counting, skills that form the foundation of text analysis, search indexing, and natural language processing tasks.

text = "the cat sat on THE mat the cat"

count = {}
for i in text.lower().split():
   count[i] = count.get(i,0)+1

print(count)   
 