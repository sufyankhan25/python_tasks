# Step 1: Initialize the library with 3 books
library = ["Harry Potter", "The Hobbit", "1984"]

print("📚 Welcome to the Library Management System!")
print("Current books in library:", library)

# Step 2: Show menu to user
print("\nChoose an action:")
print("1. Add a new book")
print("2. Check if a book is available")
print("3. Remove a book")

choice = input("Enter your choice (1/2/3): ")

# Step 3: Perform actions based on user's choice
if choice == '1':
    # Add a new book
    new_book = input("Enter the name of the new book: ")

    # Using identity operators (is / is not)
    if new_book is library[0] or new_book is library[1] or new_book is library[2]:
        print("❌ This book already exists in the library.")
    else:
        library.append(new_book)
        print("✅ Book added successfully!")
        print("Updated Library:", library)

elif choice == '2':
    # Check if a book exists
    book_name = input("Enter the book name to check: ")

    if book_name is library[0] or book_name is library[1] or book_name is library[2]:
        print("✅ The book is available in the library.")
    else:
        print("❌ The book is not available.")

elif choice == '3':
    # Remove a book
    remove_book = input("Enter the name of the book to remove: ")

    if remove_book is library[0]:
        library.remove(library[0])
    elif remove_book is library[1]:
        library.remove(library[1])
    elif remove_book is library[2]:
        library.remove(library[2])
    else:
        print("❌ The book is not found in the library.")
    
    print("Updated Library:", library)

else:
    print("⚠️ Invalid choice! Please select 1, 2, or 3.")
