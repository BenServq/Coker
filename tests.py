from operations import *

GENRES = ("Fiction", "Non-Fiction", "Sci-Fi")

# Setup
add_book("23288165910", "Object-Oriented1", "Amandus B. Coker", "Fiction", 22)
add_member("MMM001", "David Lansana", "vidolans@example.com")

# Tests
assert add_book("23288165910", "Object-Oriented2", "Amandus B. Coker", "Sci-Fi", 13) == False
assert update_member("MMM001", name="Dannette Thulla") == True
assert borrow_book("23288165910", "M001") == True
assert borrow_book("23288165910", "M001") == True
assert borrow_book("23288165910", "M001") == True
assert borrow_book("23288165910", "M001") == False  # Exceeds limit
assert return_book("23288165910", "M001") == True
assert delete_member("MMM001") == False  # Still has borrowed books