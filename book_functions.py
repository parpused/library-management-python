from connection import *

def available_books(var1, var2, var3):
    cursor.execute(
        f"SELECT {var1}, {var2}, {var3} FROM books WHERE copies_available > 0",
    )
    for row in cursor:
        print(row)
    
def view_all_books():
    cursor.execute("SELECT id, title, author FROM books")
    result = cursor.fetchall()
    print("\nBook List")
    print("-"*80)
    print(f"{'ID':<3} {'Title':<42} {'Author':<5}")
    print("-"*80)
    for row in result:
        id,title,author = row
        print(f"{id:<3} {title:<42} {author:<5}")

def add_books():
    title =  input("Enter book title: ")
    author = input("Enter books author: ")
    while True:
        copies_total = int(input("Enter total copies: "))
        if copies_total <= 0:
            print("Invalid value input, Try again")
            continue
        else:
            break
    cursor.execute(
        "INSERT INTO books (title, author, copies_total,copies_available) VALUES (?,?,?,?)",
        (title,author,copies_total,copies_total,)
    )
    connection.commit()
    print("Successfully entered the book")
    
def books_not_available():
    view_all_books()
    while True:
        try:
            book_id = int(input("Enter book id you want to delete: "))
        except ValueError:
            print("Please enter a valid integer ID")
        cursor.execute(
            "SELECT * FROM books WHERE id = ?",(book_id,)
        )
        result = cursor.fetchone()
        if not result:
            print("ID does not exists")
            return False
        choice =  input("Are you sure you want to delete this ID? (y/n): ").lower()
        if choice == 'y':
            cursor.execute(
                "UPDATE Books SET is_active = 0 WHERE id = ?",
                (book_id,))
            connection.commit()
            print(f"Book with ID({book_id}) successfully deleted!")
            return True
        else:
            print("Book not deleted")
            return False
books_not_available()
# def show_all_books(var1, var2, var3):
#     cursor.execute(f"SELECT {var1}, {var2}, {var3} FROM books")
#     result = cursor.fetchall()
#     print("\n Users List")
#     print("-"*60)
#     print(f"{'ID':<5} {'Name':<15} {'Email':<20}")
#     print("-"*60)
#     for row in result:
#         id,name,email = row
#         print(f"{id:<5} {name:<15} {email:<20}")
#     for row in cursor:
#         print(row)
      
# def borrow_return():
#     while  True:
#         choise = input("Do you want to 'borrow' or 'return':  ").lower()
#         if choise == "borrow":
#             available_books('id','title','author')
#             book_id = input("Which book you want to borrow? Enter ID: ")
#             cursor.execute(
#                 "SELECT id,title,copies_total,copies_available FROM books WHERE id = ?",(book_id,)
#             )
#             result = cursor.fetchone()
#             if not result:
#                 print("Invalid ID!")
#                 continue
#             book_id, title, copies_total, copies_available = result
            
#             if copies_available > 0:
#                 cursor.execute(
#                     "UPDATE books SET copies_available = copies_available - 1 WHERE id = ?",
#                     (book_id,))
#                 connection.commit()
#                 print(f"You borrowed '{title}'.")
#             else:
#                 print(f"No copies available for '{title}'.")
#         elif choise == "return":
#             show_all_books('id','title','author')
#             book_id = input("Which book you want to return ? Enter ID: ")
#             cursor.execute(
#                 "SELECT id,title,copies_total,copies_available FROM books WHERE id = ?",(book_id,)
#             )
#             result = cursor.fetchone()
#             if not result:
#                 if not result:
#                     print("Invalid ID!")
#                 continue
#             book_id, title, copies_total, copies_available = result
            
#             if copies_available < copies_total:
#                 cursor.execute(
#                     "UPDATE books SET copies_available = copies_available + 1 WHERE id = ?",
#                     (book_id,))
#                 connection.commit()
#                 print(f"You returned '{title}'. Copies available now: {copies_available + 1}")
#             else:
#                 print(f"All copies of '{title}' are already in the library.")
#         else:
#             print("Invalid choice! Please enter 'Borrow' or 'Return'.")
        
#         again = input("Do you want to continue? (y/n): ").lower()
#         if again == "n":
#             break


