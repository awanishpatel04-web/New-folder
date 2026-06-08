# List to store all books
books = []

# Function to add a new book
def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")

    book = {
        "title": title,
        "author": author,
        "issued": False
    }

    books.append(book)
    print("Book added successfully!")


# Function to display all books
def view_books():
    if len(books) == 0:
        print("No books available in library.")
        return

    print("\nAvailable Books:")
    for index, book in enumerate(books, start=1):
        status = "Issued" if book["issued"] else "Available"

        print(
            f"{index}. {book['title']} | "
            f"Author: {book['author']} | "
            f"Status: {status}"
        )


# Function to search a book by title
def search_book():
    title = input("Enter book title to search: ")

    for book in books:
        if book["title"].lower() == title.lower():
            print("\nBook Found")
            print(book)
            return

    print("Book not found.")


# Function to issue a book
def issue_book():
    title = input("Enter book title to issue: ")

    for book in books:
        if book["title"].lower() == title.lower():

            if book["issued"]:
                print("This book is already issued.")
            else:
                book["issued"] = True
                print("Book issued successfully.")

            return

    print("Book not found.")


# Function to return a book
def return_book():
    title = input("Enter book title to return: ")

    for book in books:
        if book["title"].lower() == title.lower():

            if not book["issued"]:
                print("This book was not issued.")
            else:
                book["issued"] = False
                print("Book returned successfully.")

            return

    print("Book not found.")


# Function to delete a book
def delete_book():
    title = input("Enter book title to delete: ")

    for book in books:
        if book["title"].lower() == title.lower():
            books.remove(book)
            print("Book deleted successfully.")
            return

    print("Book not found.")


# Main program starts here
while True:

    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        issue_book()

    elif choice == "5":
        return_book()

    elif choice == "6":
        delete_book()

    elif choice == "7":
        print("Thank you for using the Library Management System.")
        break

    else:
        print("Invalid choice. Please try again.")