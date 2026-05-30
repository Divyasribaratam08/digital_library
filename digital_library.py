books = []
issued = []
MAX_BOOKS = 10


def view_books():
    if len(books) == 0:
        print("No books available")
        return

    print("\nBOOK LIST")

    for i in range(len(books)):
        status = "Issued" if issued[i] else "Available"
        print(f"{i} - {books[i]} ({status})")


def admin_menu():
    while True:
        print("\nADMIN MENU")
        print("1. Add Book")
        print("2. View Books")
        print("3. Back")

        choice = int(input("Enter choice: "))

        if choice == 1:
            if len(books) < MAX_BOOKS:
                book_name = input("Enter book name: ")
                books.append(book_name)
                issued.append(False)
                print("Book added")
            else:
                print("Library is full")

        elif choice == 2:
            view_books()

        elif choice == 3:
            break

        else:
            print("Invalid choice")


def user_menu():
    while True:
        print("\nUSER MENU")
        print("1. View Books")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. Back")

        choice = int(input("Enter choice: "))

        if choice == 1:
            view_books()

        elif choice == 2:
            view_books()
            i = int(input("Enter book number to issue: "))

            if 0 <= i < len(books):
                if not issued[i]:
                    issued[i] = True
                    print("Book issued")
                else:
                    print("Book already issued")
            else:
                print("Invalid book number")

        elif choice == 3:
            view_books()
            r = int(input("Enter book number to return: "))

            if 0 <= r < len(books):
                if issued[r]:
                    issued[r] = False
                    print("Book returned")
                else:
                    print("This book was not issued")
            else:
                print("Invalid book number")

        elif choice == 4:
            break

        else:
            print("Invalid choice")


def main():
    while True:
        print("\nDIGITAL LIBRARY")
        print("1. Admin")
        print("2. User")
        print("3. Exit")

        choice = int(input("Enter choice: "))

        if choice == 1:
            admin_menu()

        elif choice == 2:
            user_menu()

        elif choice == 3:
            print("Exiting...")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()