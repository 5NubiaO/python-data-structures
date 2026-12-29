#Practice Problem: Define a function describe_pet(animal_type, pet_name) that prints a description of a pet. Call this function twice: once using positional arguments and once using keyword arguments.
#Exercise Purpose: This exercise demonstrates the flexibility of Python’s calling conventions. Positional arguments rely on the order of the data, while Keyword arguments use the parameter names to ensure data goes to the right place regardless of order.
def describe_pet(animal_type, pet_name):
    print("I have a", animal_type)
    print(f"My {animal_type}'s name is {pet_name}")

describe_pet("Dog", "Willie")
describe_pet(animal_type= "Hamster", pet_name= "Harry")

