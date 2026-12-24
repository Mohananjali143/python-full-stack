class Library:
    def __init__(self):
        self.books = []
    def add_book(self):
        n = int(input("How many books do you want to add "))
        for i in range(n):
            book = input("Enter book name: ")
            self.books.append(book)
        print("Books added successfully")
    def delete_book(self):
        book = input("Enter book name to delete: ")
        if book in self.books:
            self.books.remove(book)
            print("Book deleted successfully")
        else:
            print("Book not found")
    def display_books(self):
        if len(self.books) == 0:
            print("No books available")
        else:
            print("Available Books:")
            for book in self.books:
                print(book)
    def issue_book(self):
        book = input("Enter book name to issue: ")
        if book in self.books:
            self.books.remove(book)
            print("Book issued successfully")
        else:
            print("Book not available")
    def return_book(self):
        book = input("Enter book name to return: ")
        self.books.append(book)
        print("Book returned successfully")

obj = Library()
while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Delete Book")
    print("3. Display Books")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        obj.add_book()
    elif choice == 2:
        obj.delete_book()
    elif choice == 3:
        obj.display_books()
    elif choice == 4:
        obj.issue_book()
    elif choice == 5:
        obj.return_book()
    elif choice == 6:
        print("Thank you for using Library Management System")
        break
    else:
        print("Invalid choice")



