# 📚 Library Management System

A simple **Library Management System built with Python and Object-Oriented Programming (OOP)**.

The project allows students and teachers to borrow and return books, while the librarian/admin can manage the library's books.

The application also uses a **JSON file for persistent book storage**, so books are not lost when the program is closed.

---

## 🚀 Features

### 👨‍🎓 Student

A student can:

* Borrow books.
* Return borrowed books.
* View their borrowed books.
* Borrow a maximum of **3 books** at the same time.
* Only borrow books that are currently available.

### 👨‍🏫 Teacher

A teacher can:

* Borrow books.
* Return borrowed books.
* View their borrowed books.
* Borrow a maximum of **5 books** at the same time.
* Only borrow books that are currently available.

### 👨‍💼 Librarian / Admin

The librarian can:

* Add new books.
* Remove books.
* Search for books by ID or name.
* View all books.
* Manage the library collection.

### 💾 Persistent Book Storage

The project uses a `data_base.json` file to store the library's books.

When the application starts:

```text
data_base.json
    ↓
load_books()
    ↓
Book objects
    ↓
Books_list
```

When a book is added, removed, borrowed, or returned, the updated information can be saved back to the JSON file.

This means that the library data is preserved between program executions.

---

## 🏗️ Project Structure

```text
Library-Management-System/
│
├── models.py
├── main.py
├── data_base.json
└── README.md
```

### `models.py`

Contains the main classes and library logic:

* `Book`
* `User`
* `Student`
* `Teacher`
* `Librarian`

It also contains the functions responsible for loading and saving books:

```python
load_books()
save_books()
```



### `main.py`
Contains application configuration such as the admin name and password.

Example:

```python
ADMIN_NAME = "Admin"
ADMIN_PASSWORD = "1234"
```
The entry point of the application.

It handles:

* Loading books when the application starts.
* User login.
* Admin authentication.
* User type selection.
* Displaying the appropriate menu.
* Handling user choices.
* Calling the appropriate methods.

---

### `data_base.json`

Stores the books persistently in JSON format.

Example:

```json
[
    {
        "id": 1,
        "title": "Dark Knight",
        "author": "Fathy Abderabbo",
        "category": "Action",
        "status": 1
    },
    {
        "id": 2,
        "title": "Python",
        "author": "Ahmed Ali",
        "category": "Programming",
        "status": 1
    }
]
```

The `status` represents the availability of the book:

```text
1 → Available
0 → Borrowed
```

---

# 🧠 OOP Concepts Used

This project was created to practice several important Object-Oriented Programming concepts.

## 1. Classes and Objects

The project uses classes to represent real-world entities.

For example:

```python
class Book:

    def __init__(self, id, title, author, category):
        self.book_id = id
        self.title = title
        self.author = author
        self.category = category
        self.status = 1
```

A book can then be created as:

```python
book = Book(
    1,
    "Python Programming",
    "John Smith",
    "Programming"
)
```

---

## 2. Encapsulation

Each object stores its own data.

A `Book` contains:

```text
book_id
title
author
category
status
```

A `Student` or `Teacher` contains:

```text
id
name
borrowed_book
borrowed_books_name
```

This keeps the data associated with the object that owns it.

---

## 3. Inheritance

`Student`, `Teacher`, and `Librarian` inherit from the `User` class.

```text
                 User
              /    |    \
             /     |     \
        Student  Teacher  Librarian
```

For example:

```python
class Student(User):
    ...
```

The child classes inherit common attributes and behavior from `User`.

---

## 4. Abstraction

The `User` class is an abstract class:

```python
from abc import ABC, abstractmethod

class User(ABC):
```

It defines methods that every user type should implement:

```python
@abstractmethod
def borrow(self, book_name):
    pass

@abstractmethod
def return_book(self, book_name):
    pass

@abstractmethod
def show_menu(self):
    pass
```

This ensures that the child classes provide their own implementations.

---

## 5. Polymorphism

Different classes implement the same methods differently.

For example:

```python
Student.borrow()
Teacher.borrow()
```

Both can be called through:

```python
Client.borrow(book_name)
```

The actual behavior depends on the type of `Client`.

The same concept is used with:

```python
Client.show_menu()
```

The correct menu is displayed depending on whether `Client` is a:

* `Student`
* `Teacher`
* `Librarian`

---

# 💾 JSON Persistence

The project uses Python's built-in `json` module to persist books.

### Loading books

At application startup:

```python
load_books()
```

The function reads:

```text
data_base.json
```

and converts the JSON data into `Book` objects.

Conceptually:

```text
JSON Dictionary
       ↓
    Book(...)
       ↓
Books_list
```

---

### Saving books

The `save_books()` function converts the current `Book` objects into dictionaries and writes them back to:

```text
books.json
```

For example:

```python
{
    "id": book.book_id,
    "title": book.title,
    "author": book.author,
    "category": book.category,
    "status": book.status
}
```

This allows the application to preserve the library state after the program closes.

---

# 📖 Book Management

Every book has:

```python
book_id
title
author
category
status
```

The status is represented as:

```text
1 → Available
0 → Borrowed
```

When a user borrows a book:

```python
book.status = 0
```

When the user returns it:

```python
book.status = 1
```

This prevents a borrowed book from being borrowed by another user.

---

# 👥 User Limits

Different types of users have different borrowing limits.

### Student

```python
class Student(User):
    max_book = 3
```

Maximum:

```text
3 books
```

### Teacher

```python
class Teacher(User):
    max_book = 5
```

Maximum:

```text
5 books
```

---

# 🔐 Admin Authentication

The application supports an admin/librarian login.

The user's name is checked against:

```python
ADMIN_NAME
```

If the name belongs to the admin, the application asks for a password.

```text
Enter Your Name: Admin

Enter Your Password: ****

Welcome Admin
```

The authenticated user is then created as a:

```python
Librarian
```

---

# 🔄 Application Flow

The application starts by loading the books:

```text
                  Start
                    │
                    ▼
              load_books()
                    │
                    ▼
               data_base.json
                    │
                    ▼
               Books_list
                    │
                    ▼
               Enter Name
                    │
          ┌─────────┴─────────┐
          │                   │
        Admin              Normal User
          │                   │
          ▼                   ▼
      Password           Select Position
          │              /            \
          ▼             /              \
     Librarian       Student          Teacher
          │              \              /
          │               \            /
          └────────────────┴──────────┘
                           │
                           ▼
                       Show Menu
```

---

# 📋 Menus

## Student / Teacher Menu

```text
===== Student Menu =====

1. Borrow Book
2. Return Book
3. Show Borrowed Books
4. Show All Books
5. Exit
```

Teachers have the same basic operations but can borrow up to 5 books.

---

## Librarian Menu

```text
===== Librarian Menu =====

1. Add Book
2. Remove Book
3. Search Book
4. View All Books
5. Exit
```

---

# 💻 Example

### Starting the application

```text
Welcome To Our Library

Enter Your Name: Fathy

What is Your Job (1-Student / 2-Prof): 1

Enter ID: 101

===== Student Menu =====

1. Borrow Book
2. Return Book
3. Show Borrowed Books
4. Show All Books
5. Exit

Enter Your Choice: 1

Enter Book Name: Dark Knight

You have borrowed 'Dark Knight'.
Your borrowed books = 1
```

The book's status is then changed:

```text
1 → 0
```

and the updated library state can be saved to:

```text
data_base.json
```

When the program is started again, `load_books()` restores the book with its saved status.

---

# 🛠️ Technologies

The project currently uses:

* **Python**
* Object-Oriented Programming
* Abstract Base Classes (`ABC`)
* Inheritance
* Polymorphism
* Encapsulation
* Lists
* Dictionaries
* JSON
* File I/O
* Command Line Interface (CLI)

No external libraries are required.

---

# ▶️ How to Run

Clone or download the project.

Navigate to the project directory:

```bash
cd Library-Management-System
```

Run:

```bash
python main.py
```

Make sure `data_base.json` is available in the expected project directory.

---

# 🔮 Future Improvements

Possible improvements include:

* Replace JSON storage with PostgreSQL or another database.
* Add persistent user accounts.
* Improve authentication and password security.
* Add book ISBNs.
* Add due dates.
* Add late-return fines.
* Add book categories and filtering.
* Add book borrowing history.
* Add a graphical user interface.
* Build a REST API using FastAPI or Django.
* Add unit tests.
* Add logging.
* Separate business logic from the CLI interface.

---

# 🎯 Project Goal

The main goal of this project is to practice **Object-Oriented Programming in Python** by building a small real-world application.

The project demonstrates how:

```text
Classes
Objects
Inheritance
Abstraction
Polymorphism
Encapsulation
JSON Persistence
File I/O
```

can work together to create a simple but functional Library Management System.

---

## 👨‍💻 Author

**Fathy Pepo**

Python / OOP Learning Project
