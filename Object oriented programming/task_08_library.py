class Book:
    def __init__(self, title, author, isbn, availability=True):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.availability = availability

    def borrow_book(self):
        if not self.availability:
            print(f"'{self.title}' is already borrowed and currently unavailable.")
            return
        self.availability = False
        print(f"You have borrowed '{self.title}'.")

    def return_book(self):
        if self.availability:
            print(f"'{self.title}' was not borrowed.")
            return
        self.availability = True
        print(f"'{self.title}' has been returned and is now available.")

    def display_book_info(self):
        status = "Available" if self.availability else "Borrowed"
        print(f"Title: {self.title}, Author: {self.author}, ISBN: {self.isbn}, Status: {status}")


book = Book("Clean Code", "Robert C. Martin", "978-0132350884")
book.display_book_info()
book.borrow_book()
book.borrow_book()
book.display_book_info()
book.return_book()
book.return_book()
book.display_book_info()
