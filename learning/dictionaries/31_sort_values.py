#Problem Statement: Write a Python program to sort a dictionary’s items based on their values in ascending order.

#Purpose: This exercise helps you practice working with dictionary methods, using the sorted() function with a custom key, and reconstructing a dictionary from sorted pairs – skills useful in ranking, leaderboards, and data ordering tasks.

scores = {"Alice": 88, "Bob": 72, "Charlie": 95, "Diana": 60}

sorts= dict(sorted(scores.items(), key=lambda item: item[1], reverse=True))
print(sorts)
#key=lambda item: item[1] == Tells sorted() to compare items by their second element (the value), not the key.
#To sort in descending order