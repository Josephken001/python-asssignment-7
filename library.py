"""
Library Management System

Task:
- Create functions to manage a library using dictionaries and lists.
- Each book is stored in a dictionary with fields: { "id": int, "title": str, "author": str, "available": bool }
- Users can borrow and return books.
- Support *args for searching books by multiple fields (title, author).
- Support **kwargs for adding optional book details like "year", "genre".


// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Books as a Book class.
- Library as a Library class with borrow() and return() methods.
"""

library = []

def add_book(book_id, title, author, **kwargs):
    """Add a new book into the library with flexible details.
        return "Book {book_title} added successfully!"
    """
    book = {
        "id": book_id,
        "title": title,
        "author": author,
        "available": True 
    } 
    
    book.update(kwargs)
    library.append(book)
    return f"Book '{title}' added successfully!"
    
def search_books(search_param):
    """Search for books by multiple keywords (title, author).
    return books that match search description.
    """
    results = []
    for book in library:
        for param in search_param:
            if (param.lower() in book["title"].lower() or
                param.lower() in book["author"].lower()):
                results.append(book)
                break  # to avoid adding same book twice
    return results

def borrow_book(book_id):
    """Borrow a book if available (msg: You borrowed {book_title}).
        else-> msg: Book {book_title} not available
    """
    """Borrow a book if available."""
    for book in library:
        if book["id"] == book_id:
            if book["available"]:
                book["available"] = False
                return f"You borrowed '{book['title']}'."
            else:
                return f"Book '{book['title']}' not available."
    return "Book not found."

def return_book(book_id):
    """Return a borrowed book."""
    for book in library:
        if book["id"] == book_id:
            if not book["available"]:
                book["available"] = True
                return f"You returned '{book['title']}'."
            else:
                return f"Book '{book['title']}' was not borrowed."
    return "Book not found."

print(add_book(1, "Things Fall Apart", "Chinua Achebe", year=1958, genre="Novel"))
print(add_book(2, "Purple Hibiscus", "Chimamanda Ngozi Adichie", year=2003))

print(search_books("Achebe"))
print(search_books("Purple"))

print(borrow_book(1))   # Borrow Achebe's book
print(borrow_book(1))   # Try again, should fail
print(return_book(1))   # Return it
