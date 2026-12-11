class Library:
    def __init__(self, book_id, title, author, available=True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = available

    def display_book(self):
        if self.available:
            status = "Available"
        else:
            status = "Borrowed"
        print(self.book_id, "-", self.title, "by", self.author, "(", status, ")")

    def borrow_book(self):
        if self.available:
            self.available = False
            print(self.title, "has been borrowed.")
        else:
            print(self.title, "is already borrowed.")

    def return_book(self):
        if not self.available:
            self.available = True
            print(self.title, "has been returned.")
        else:
            print(self.title, "was not borrowed.")


books = []

def add_book(book):
    books.append(book)

def display_all_books():
    for b in books:
        b.display_book()


b1 = Library(101, "Python Basics", "John Smith")
b2 = Library(102, "Data Structures", "Alice Brown")
b3 = Library(103, "Clean Code", "Robert Martin")
b4 = Library(104, "Algorithms", "Thomas Cormen")
b5 = Library(105, "AI Fundamentals", "David Lee")

add_book(b1)
add_book(b2)
add_book(b3)
add_book(b4)
add_book(b5)

display_all_books()
b1.borrow_book()
b1.borrow_book()
b2.return_book()
b1.return_book()
display_all_books()
