# name-Nolly M.O.H Wilson bsem 1104
GENRES = ("Fiction", "Non-Fiction", "Sci-Fi", "History")

# Dictionary to store all books
# Example: books = {"123": {"title": "Book A", "author": "John", "genre": "Fiction", "total": 3, "available": 3}}
books = {}

# List to store members
# Example: members = [{"id": "1", "name": "Michael", "email": "mike@gmail.com", "borrowed": []}]
members = []



def add_book():
    isbn = input("Enter book ISBN: ")

    if isbn in books:
        print("Book already exists!")
        return

    title = input("Enter book title: ")
    author = input("Enter author: ")
    genre = input(f"Enter genre {GENRES}: ")

    if genre not in GENRES:
        print("Invalid genre!")
        return

    total = int(input("Enter number of copies: "))

    books[isbn] = {"title": title, "author": author, "genre": genre, "total": total, "available": total}
    print("Book added successfully!")

def add_member():
    member_id = input("Enter member ID: ")

    # Check if ID already exists
    for member in members:
        if member["id"] == member_id:
            print("Member already exists!")
            return

    name = input("Enter member name: ")
    email = input("Enter member email: ")

    members.append({"id": member_id, "name": name, "email": email, "borrowed": []})
    print("Member added successfully!")

def search_book():
    keyword = input("Enter book title or author: ").lower()
    found = False

    for isbn, book in books.items():
        if keyword in book["title"].lower() or keyword in book["author"].lower():
            print(f"ISBN: {isbn} | {book['title']} by {book['author']} | Genre: {book['genre']} | Available: {book['available']}")
            found = True

    if not found:
        print("No books found!")


def borrow_book():
    member_id = input("Enter member ID: ")
    isbn = input("Enter book ISBN: ")

    # Find member
    member = None
    for m in members:
        if m["id"] == member_id:
            member = m
            break

    if not member:
        print("Member not found!")
        return

    if isbn not in books:
        print("Book not found!")
        return

    book = books[isbn]

    if book["available"] == 0:
        print("Book not available right now!")
        return

    if len(member["borrowed"]) >= 3:
        print("You have already borrowed 3 books!")
        return

    member["borrowed"].append(isbn)
    book["available"] -= 1
    print(f"You borrowed '{book['title']}' successfully!")

def return_book():
    member_id = input("Enter member ID: ")
    isbn = input("Enter book ISBN: ")

    member = None
    for m in members:
        if m["id"] == member_id:
            member = m
            break

    if not member:
        print("Member not found!")
        return

    if isbn not in member["borrowed"]:
        print("This member did not borrow that book!")
        return

    member["borrowed"].remove(isbn)
    books[isbn]["available"] += 1
    print(f"Book '{books[isbn]['title']}' returned successfully!")


def main():
    while True:
        print("\n===== SIMPLE LIBRARY MENU =====")
        print("1. Add Book")
        print("2. Add Member")
        print("3. Search Book")
        print("4. Borrow Book")
        print("5. Return Book")
        print("6. Exit")
        print("===============================")

        choice = input("Enter choice (1-6): ")

        if choice == "1":
            add_book()
        elif choice == "2":
            add_member()
        elif choice == "3":
            search_book()
        elif choice == "4":
            borrow_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")



main()
