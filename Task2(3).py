print("=== Store Inventory System ===")

inventory = {}

num_items = int(input("How many items do you want to add? "))

for i in range(num_items):
    item = input(f"\nEnter name of item {i+1}: ")
    quantity = int(input(f"Enter quantity for '{item}': "))
    inventory[item] = quantity

print("\n=== Final Inventory List ===")
for item, qty in inventory.items():
    print(f"{item:<15} : {qty}")
