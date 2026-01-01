book_codes = ["FIC10521HAR", "BIO20753OXF", "SCI30584PEN"]

for code in book_codes:
    category = code[0:3]
    shelf_number = code[3:5]
    book_number = code[5:8]
    publisher_code = code[8:11]

    print("Book Code:", code)
    print("Category:", category)
    print("Shelf Number:", shelf_number)
    print("Book Number:", book_number)
    print("Publisher Code:", publisher_code)
    print("-" * 30)

print("Books grouped by Category:")
categories = {}
for code in book_codes:
    category = code[0:3]
    categories.setdefault(category, []).append(code)
for cat, books in categories.items():
    print(cat, ":", books)

print("\nBooks grouped by Publisher:")
publishers = {}
for code in book_codes:
    publisher = code[8:11]
    publishers.setdefault(publisher, []).append(code)
for pub, books in publishers.items():
    print(pub, ":", books)
