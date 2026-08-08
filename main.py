from models import *

ADMIN_NAME="Admin"
ADMIN_PASSWORD= "123"
load_books()

print("Welcome To Our Library")

Client = None

Name = input("Enter Your Name: ")

if Name == ADMIN_NAME:

    password = input("Enter Your Password: ")

    if password == ADMIN_PASSWORD:
        print("Welcome Admin")
        Client = Librarian("Admin", Name)
    else:
        print("Wrong Password")

else:

    Position = input("What is Your Job (1-Student / 2-Prof): ")

    if Position == "1":
        id = input("Enter ID: ")
        Client = Student(id, Name)

    elif Position == "2":
        id = input("Enter ID: ")
        Client = Teacher(id, Name)

    else:
        print("Invalid Option")


if Client is not None:

    while True:

        Client.show_menu()

        Choice = input("Enter Your Choice: ")

        if isinstance(Client, (Student, Teacher)):

            if Choice == "1":

                book_name = input("Enter Book Name: ")
                Client.borrow(book_name)

            elif Choice == "2":

                book_name = input("Enter Book Name: ")
                Client.return_book(book_name)

            elif Choice == "3":

                print("\nYour Borrowed Books:")

                if len(Client.borrowed_books_name) == 0:
                    print("You don't have any borrowed books.")

                else:
                    for book in Client.borrowed_books_name:
                        print(f"- {book}")

            elif Choice == "4":

                print("Goodbye!")
                break

            else:
                print("Invalid Choice!")

        elif isinstance(Client, Librarian):

            if Choice == "1":

                print("\nEnter Book Information:")

                book_id = input("Book ID: ")
                title = input("Book Title: ")
                author = input("Author: ")
                category = input("Category: ")

                info = {
                    "id": book_id,
                    "title": title,
                    "author": author,
                    "category": category
                }

                Client.add_book(info)

            elif Choice == "2":

                book_id = input("Enter Book ID to remove: ")
                Client.remove_book(book_id)

            elif Choice == "3":

                print("\nSearch Book")

                search_type = input(
                    "Search by (1-ID / 2-Name): "
                )

                if search_type == "1":

                    book_id = input("Enter Book ID: ")
                    Client.search_book(id=book_id)

                elif search_type == "2":

                    book_name = input("Enter Book Name: ")
                    Client.search_book(name=book_name)

                else:
                    print("Invalid Option!")

            elif Choice == "4":
                Client.view_all_book()
            elif Choice == "5":
                print("Goodbye Admin!")
                break
            else:
                print("Invalid Choice!")