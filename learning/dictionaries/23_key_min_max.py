#Problem Statement: Write a Python program to find the key associated with the smallest numerical value in a dictionary.

#Purpose: Locating the key of a minimum value is essential in ranking and optimisation tasks such as identifying the lowest-priced item, the least-visited page, or the team member with the fewest assigned tasks.

stock = {"apples": 34, "bananas": 12, "oranges": 57, "grapes": 8, "mangoes": 23}

mini = min(stock, key=stock.get)

print('Lowest item in stock:',mini,'with',stock[mini])

scores = {"Alice": 88, "Bob": 95, "Carol": 72, "Dave": 95, "Eve": 84}
maxim = max(scores, key=scores.get)
print('Maximun score:',maxim, 'with', scores[maxim])