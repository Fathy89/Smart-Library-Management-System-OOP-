from abc import ABC, abstractmethod
import json 

Books_list = []


def load_books():
    try:
        with open("data_base.json", "r") as file:
            books_data = json.load(file)

        for book_data in books_data:
            book = Book(
                book_data["id"],
                book_data["title"],
                book_data["author"],
                book_data["category"]
            )

            book.status = book_data["status"]

            Books_list.append(book)

    except FileNotFoundError:
        print("data_base.json not found. Starting with an empty library.")

def save_books() : 

    books_data = []

    for book in Books_list:

        books_data.append({
            "id": book.book_id,
            "title": book.title,
            "author": book.author,
            "category": book.category,
            "status": book.status
        })

    with open("books.json", "w") as file:
        json.dump(books_data, file, indent=4)

class Book:

    def __init__(self, id, title, author, category):
        self.book_id = id
        self.title = title
        self.author = author
        self.category = category

        # 1 = available
        # 0 = borrowed
        self.status = 1

    def display_info(self):
        print(
                    f"""
        Book ID   = {self.book_id}
        Title     = {self.title}
        Author    = {self.author}
        Category  = {self.category}
        Status    = {"Available" if self.status == 1 else "Borrowed"}
        """
        )

    def borrow_book(self):
        if self.status == 0:
            return "The book is borrowed right now! Come back later."

        self.status = 0
        return "The book has been borrowed successfully."

    def return_book(self):
        self.status = 1
        return "The book has been returned to the library."


class User(ABC):

    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.borrowed_book = 0
        self.borrowed_books_name = []

    @abstractmethod
    def borrow(self, book_name):
        pass

    @abstractmethod
    def return_book(self, book_name):
        pass

    @abstractmethod
    def show_menu(self):
        pass


class Student(User):

    max_book = 3

    def __init__(self, id, name):
        super().__init__(id, name)

    def borrow(self, book_name):

        # Check maximum number of books
        if self.borrowed_book >= Student.max_book:
            print("You can only borrow 3 books at the same time.")
            return

        # Search for the book
        for book in Books_list:

            if book.title == book_name:

                # Check availability
                if book.status == 0:
                    print("Sorry, this book is not available right now!")
                    return

                # Borrow the book
                book.borrow_book()

                self.borrowed_book += 1
                self.borrowed_books_name.append(book.title)

                print(
                    f"You have borrowed '{book_name}'. "
                    f"Your borrowed books = {self.borrowed_book}"
                )
                save_books()
                return

        print("Sorry, this book does not exist.")

    def return_book(self, book_name):

        # Check whether the student actually borrowed this book
        if book_name not in self.borrowed_books_name:
            print("You don't have this book.")
            print("Your borrowed books are:")

            for book in self.borrowed_books_name:
                print(f"- {book}")

            return

        # Find the book
        for book in Books_list:

            if book.title == book_name:

                book.return_book()

                self.borrowed_book -= 1
                self.borrowed_books_name.remove(book_name)

                print(
                    f"Book '{book_name}' has been returned. "
                    f"Your borrowed books = {self.borrowed_book}"
                )
                save_books()

                return

    def show_menu(self):
        print(
                    """
        ===== Student Menu =====

        1. Borrow Book
        2. Return Book
        3. Show Borrowed Books
        4. Exit
        """
                )


class Teacher(User):

    max_book = 5

    def __init__(self, id, name):
        super().__init__(id, name)

    def borrow(self, book_name):

        if self.borrowed_book >= Teacher.max_book:
            print("You can only borrow 5 books at the same time.")
            return

        for book in Books_list:

            if book.title == book_name:

                if book.status == 0:
                    print("Sorry, this book is not available right now!")
                    return

                book.borrow_book()

                self.borrowed_book += 1
                self.borrowed_books_name.append(book.title)

                print(
                    f"You have borrowed '{book_name}'. "
                    f"Your borrowed books = {self.borrowed_book}"
                )
                save_books()

                return

        print("Sorry, this book does not exist.")

    def return_book(self, book_name):

        if book_name not in self.borrowed_books_name:
            print("You don't have this book.")
            return

        for book in Books_list:

            if book.title == book_name:

                book.return_book()

                self.borrowed_book -= 1
                self.borrowed_books_name.remove(book_name)

                print(
                    f"Book '{book_name}' has been returned. "
                    f"Your borrowed books = {self.borrowed_book}"
                )
                save_books()

                return

    def show_menu(self):
        print(
            """
        ===== Teacher Menu =====

        1. Borrow Book
        2. Return Book
        3. Show Borrowed Books
        4. Exit
        """
        )


class Librarian(User):

    def __init__(self, id, name):
        super().__init__(id, name)

    def add_book(self, info: dict):

        # Check whether ID already exists
        for book in Books_list:

            if book.book_id == info["id"]:
                print("Book ID already exists!")
                return

        new_book = Book(**info)
        Books_list.append(new_book)
        save_books()

        print("Book added successfully.")

    def remove_book(self, id):

        for book in Books_list:

            if book.book_id == id:
                Books_list.remove(book)
                print("Book removed successfully.")
                save_books()

                return

        print("Book not found.")

    def search_book(self, id=None, name=None):

        for book in Books_list:

            if book.book_id == id or book.title == name:

                print("== WE FOUND IT! ==")
                book.display_info()
                return

        print("Book not found.")

    def view_all_book(self):

        if not Books_list:
            print("There are no books in the library.")
            return

        for book in Books_list:
            book.display_info()

    def borrow(self, book_name):
        print("Librarians cannot borrow books.")

    def return_book(self, book_name):
        print("Librarians cannot return books.")

    def show_menu(self):
        print(
                    """
        ===== Librarian Menu =====

        1. Add Book
        2. Remove Book
        3. Search Book
        4. View All Books
        5. Exit
        """
        )