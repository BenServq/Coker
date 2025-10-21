from operations import *

GENRES = ("Fiction", "Non-Fiction", "Sci-Fi")

# Add books
add_book("111", "The Hobbit", "J.R.R. Tolkien", "Fiction", 3)
add_book("222", "A Brief History of Time", "Stephen Hawking", "Non-Fiction", 2)
add_book("333", "Dune", "Frank Herbert", "Sci-Fi", 4)
add_book("444", "1984", "George Orwell", "Fiction", 5)
add_book("555", "Clean Code", "Robert C. Martin", "Non-Fiction", 1)

# Add members
add_member("MMM001", "Dannette Thulla", "dan@example.com")
add_member("MMM002", "Amandus B. Coker", "bcok@example.com")
add_member("MMM003", "Pythonista", "py@example.com")

# Operations
print("Search by author 'George':", search_books("George", by="author"))
update_member("MMM002", email="bob.bcok@example.com")
borrow_book("111", "MMM001")
borrow_book("222", "MMM001")
borrow_book("333", "MMM001")
borrow_book("444", "MMM001")  # Should fail
return_book("222", "MMM001")
delete_book("555")  # Should succeed
delete_member("MMM003")  # Should succeed

# Final state
print(f"\nBooks:\n{books}")
print(f"\nMembers:\n{members}")