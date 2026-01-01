inventory = {
    "Laptop": 10,
    "Smartphone": 25,
    "Tablet": 15,
    "Headphones": 30,
    "Smartwatch": 20
}

inventory["Smartphone"] += 10
inventory["Headphones"] += 5

sold_item = inventory.popitem()
print(f"Sold Item: {sold_item[0]}, Quantity: {sold_item[1]}")

camera_stock = inventory.get("Camera", "Out of Stock")
print(f"Camera Stock: {camera_stock}")

print("\nUpdated Inventory:")
for item, quantity in inventory.items():
    print(f"{item}: {quantity}")
