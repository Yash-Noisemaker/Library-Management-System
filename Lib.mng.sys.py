class Book:
    def __init__(self, title, author, isbn, quantity):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.quantity = quantity
        self.borrowed = 0
        self.available = quantity
    
    def get_info(self):
        print("\nAbout Book:")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"ISBN: {self.isbn}")
        print(f"Total Copies: {self.quantity}")
        print(f"Borrowed Copies: {self.borrowed}")
        print(f"Available Copies: {self.available}")
    
    def check_availability(self):
        if self.available > 0:
            print(f"Yes, '{self.title}' is available to borrow.")
            return True
        else:
            print(f"Sorry, '{self.title}' is not available to borrow.")
            return False
    
    def borrow_book(self):
        if self.available > 0:
            self.borrowed += 1
            self.available -= 1
            print(f"Book borrowed successfully. Available copies: {self.available}")
            return True
        else:
            print("Sorry, this book is not available for borrowing.")
            return False
    
    def return_book(self):
        if self.borrowed > 0:
            self.borrowed -= 1
            self.available += 1
            print(f"Book returned successfully. Available copies: {self.available}")
            return True
        else:
            print("No books are currently borrowed that can be returned.")
            return False


class EBook(Book):
    def __init__(self, title, author, isbn, quantity, file_format, file_path):
        super().__init__(title, author, isbn, quantity)
        self.file_format = file_format
        self.file_path = file_path

    def get_info(self):
        super().get_info()
        print(f"Format: {self.file_format}")
        print(f"File Path: {self.file_path}")

    def download_book(self):
        if self.borrowed > 0:
            print(f"Downloading '{self.title}' in {self.file_format} format...")
            print(f"File will be saved to: {self.file_path}")
            print("Download completed successfully!")
            return True
        else:
            print("You need to borrow the book first before downloading.")
            return False


class Library:
    def __init__(self, name):
        self.name = name
        self.inventory = {}
    
    def add_book(self, book):
        self.inventory[book.isbn] = book
        print(f"Book '{book.title}' added to library inventory.")
    
    def find_book(self, isbn):
        if isbn in self.inventory:
            return self.inventory[isbn]
        else:
            print("Book not found in the library.")
            return None
    
    def display_all_books(self):
        print(f"\n{'='*50}")
        print(f"Library: {self.name}")
        print(f"{'='*50}")
        if not self.inventory:
            print("No books in the library.")
            return
        
        for isbn, book in self.inventory.items():
            print(f"ISBN: {isbn} | Title: {book.title} | Author: {book.author} | Available: {book.available}/{book.quantity}")
    
    def borrow_book(self, isbn):
        book = self.find_book(isbn)
        if book:
            if book.check_availability():
                return book.borrow_book()
        return False
    
    def return_book(self, isbn):
        book = self.find_book(isbn)
        if book:
            return book.return_book()
        return False


# Library.1
my_library = Library("City Central Library")

# Books
book1 = Book("One Piece", "Eiichiro Oda", 5423159874535, 5)
ebook1 = EBook("One Piece - Digital", "Eiichiro Oda", 5423159874536, 1000, "PDF", "/books/one_piece.pdf")
book2 = Book("Harry Potter", "J.K. Rowling", 1234567890123, 3)

# Adding books in library
my_library.add_book(book1)
my_library.add_book(ebook1)
my_library.add_book(book2)

# Library.2
my_library.display_all_books()

# For USer
while True:
    print("\n" + "="*50)
    print("LIBRARY MANAGEMENT SYSTEM")
    print("="*50)
    print("1. Display all books")
    print("2. Find a book by ISBN")
    print("3. Borrow a book")
    print("4. Return a book")
    print("5. Exit")
    
    choice = input("\nEnter your choice (1-5): ")
    
    if choice == "1":
        my_library.display_all_books()
        
    elif choice == "2":
        try:
            isbn = int(input("Enter ISBN: "))
            book = my_library.find_book(isbn)
            if book:
                book.get_info()
        except ValueError:
            print("Please enter a valid ISBN number.")
            
    elif choice == "3":
        try:
            isbn = int(input("Enter ISBN of the book you want to borrow: "))
            book = my_library.find_book(isbn)
            if book:
                if book.borrow_book():
                    if isinstance(book, EBook):
                        download = input("Would you like to download the eBook? (yes/no): ").lower()
                        if download == "yes":
                            book.download_book()
        except ValueError:
            print("Please enter a valid ISBN number.")
            
    elif choice == "4":
        try:
            isbn = int(input("Enter ISBN of the book you want to return: "))
            my_library.return_book(isbn)
        except ValueError:
            print("Please enter a valid ISBN number.")
            
    elif choice == "5":
        print("Thank you for using the Library Management System!")
        break
        
    else:
        print("Invalid choice. Please try again.")