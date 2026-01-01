cart = {
    "T-shirt": "19.99",
    "Jeans": "39.50",
    "Sneakers": "59.99",
    "Hat": "15.00"
}
subtotal = 0
print("Shopping Cart Details:")
print("-" * 30)
for item, price_str in cart.items():
    price = float(price_str)
    subtotal += price
    print(f"{item}: ${price:.2f}")

discount_rate = 0.10
discount_amount = subtotal * discount_rate
final_total = subtotal - discount_amount

print("-" * 30)
print(f"Subtotal: ${subtotal:.2f}")
print(f"Discount (10%): -${discount_amount:.2f}")
print(f"Final Total: ${final_total:.2f}")
