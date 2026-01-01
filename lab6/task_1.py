def calculate_total(prices, discount_rate, tax_rate):
    # 1. Calculate subtotal
    subtotal = sum(prices)

    # 2. Apply discount
    discount_amount = subtotal * (discount_rate / 100)
    discounted_total = subtotal - discount_amount

    # 3. Apply tax
    tax_amount = discounted_total * (tax_rate / 100)

    # 4. Final total
    final_total = discounted_total + tax_amount

    # 5. Return value rounded to 2 decimals
    return round(final_total, 2)

cart = [100, 200, 50]   # item prices
discount = 10           # 10% discount
tax = 5                 # 5% tax

print(calculate_total(cart, discount, tax))
