from BookQ1 import BookQ1

books = {}

while True:
    print("\n----- BOOK MANAGEMENT SYSTEM -----")
    print("a. Add Book")
    print("b. Delete Book by ID")
    print("c. Display All Books")
    print("d. Search Book by ID")
    print("e. Exit")

    choice = input("Enter your choice: ")

    if choice == 'a':
        bid = int(input("Enter Book ID: "))

        if bid in books:
            print("Book ID already exists!")
        else:
            name = input("Enter Book Name: ")
            price = float(input("Enter Book Price: "))
            author = input("Enter Author Name: ")

            b = books(bid, name, price, author)
            books[bid] = b

            print("Book Added Successfully!")

    elif choice == 'b':
        bid = int(input("Enter Book ID to delete: "))

        if bid in books:
            del books[bid]
            print("Book Deleted Successfully!")
        else:
            print("Book Not Found!")

    elif choice == 'c':
        if len(books) == 0:
            print("No Books Available!")
        else:
            print("\n----- ALL BOOK DETAILS -----")
            for bid, book in books.items():
                book.display()
                print("--------------------")

    elif choice == 'd':
        bid = int(input("Enter Book ID to search: "))

        if bid in books:
            print("\nBook Found!")
            books[bid].display()
        else:
            print("Book Not Found!")

    elif choice == 'e':
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
