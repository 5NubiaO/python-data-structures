#Practice Problem: Create a function print_info(**kwargs) that accepts an arbitrary number of keyword arguments and prints the key-value pairs.
#Exercise Purpose: While *args handles a list of values, **kwargs (keyword arguments) handles named data as a dictionary. This is standard practice in Python for functions that need to handle optional configuration settings or metadata.

def print_info(**kwargs):
    for key, values in kwargs.items():
        print(f"{key}:{values}")

    #print({key:values for key,values in kwargs.items()}) --optional and it prints the values as a dict:{'name': 'Alice', 'age': 30, 'city': 'New York'} 
print_info(name="Alice", age=30, city="New York")
