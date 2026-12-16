products = [
    {"name": "Laptop", "category": "Electronics"},
    {"name": "Phone", "category": "Electronics"},
    {"name": "Shirt", "category": "Clothing"},
    {"name": "Jeans", "category": "Clothing"},
    {"name": "Apple", "category": "Food"}
]

data = {
    category:
    [name.get('name') for name in products
     if name.get('category')== category]
     for category in {category.get('category') for category in products}
}

print(data)