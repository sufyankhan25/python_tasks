books = {
    "The Great Gatsby": 15.99,
    "To Kill a Mockingbird": 12.49,
    "1984": 10.99,
    "Pride and Prejudice": 9.99,
    "Moby Dick": 8.99
}

backup_books = books.copy()

print("Current Inventory:")
for title, price in books.items():
    print(f"{title}: ${price}")

total_value = sum(books.values())
print(f"\nTotal value of all books: ${total_value}")

sold_book = "1984"
if sold_book in books:
    sold_price = books.pop(sold_book)
    print(f"\nBook sold: '{sold_book}' for ${sold_price}")
else:
    print(f"\n'{sold_book}' is not available in inventory.")

print("\nUpdated Inventory:")
for title, price in books.items():
    print(f"{title}: ${price}")
