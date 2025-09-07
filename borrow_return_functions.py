from connection import  *
from user_functions import *
from book_functions import *
from datetime import  *  

def date_validate(date):
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def view_all_borrowing():
    cursor.execute(
        "SELECT * FROM borrowing"
    )
    for row in cursor:
        print(row)
        

def borrow_id_validate(borrow_id):
    cursor.execute("SELECT * FROM borrowing WHERE id = ?",(borrow_id,))
    result = cursor.fetchone()
    if result:
        return True
    else:
        return False
    
def user_id_validate(user_id):
        cursor.execute(
            "SELECT * FROM users WHERE id = ?",(user_id,)
        )
        result = cursor.fetchone()
        if result:
            return True            
        else:
            print("Invalid ID")
            return False

def book_id_validate(book_id):
        cursor.execute(
            "SELECT * FROM books WHERE id = ?",(book_id,)
        )
        result = cursor.fetchone()
        if result:
            return True            
        else:
            print("Invalid ID")
            return False
        
def borrow(book_id):
    cursor.execute(
        "SELECT id,copies_available FROM books WHERE id = ?",(book_id,))
    result = cursor.fetchone()
    if result:
        book_id,copies_available = result
        if copies_available > 0:
            cursor.execute(
                "UPDATE books SET copies_available = copies_available - 1 WHERE id = ?",(book_id,))
            connection.commit()
            return True
        else:
            return False
    else:
        return False    

def return_book(book_id):
    cursor.execute(
        "SELECT id,copies_total,copies_available FROM books WHERE id = ?",(book_id,))
    result = cursor.fetchone()
    if result:
        book_id,copies_total,copies_available = result
        if copies_available < copies_total:
            cursor.execute("UPDATE books SET copies_available = copies_available + 1 WHERE id = ?",(book_id,))
            connection.commit()
            return True
        else:
            return False
    else:
        return False   

def update_return():
    view_all_borrowing()
    while True:
        borrow_id = input("Enter borrow ID: ")
        if borrow_id_validate(borrow_id=borrow_id):
             break
        else:
            print("Invalid ID")
            return False       
    cursor.execute(
        "SELECT return_date FROM borrowing WHERE id = ? AND return_date IS NULL",(borrow_id,)
    )
    result = cursor.fetchone()
    if not result:
        print("The book with this id has already been returned")
        return False
    while True:
        return_date = input("Enter return date in YYYY-MM-DD format: ")
        if not date_validate(return_date):
            print("Invalid date format, please use YYYY-MM-DD")
            return False
        cursor.execute("SELECT borrow_date FROM borrowing WHERE id = ?",(borrow_id,))
        result_1 = cursor.fetchone()
        borrow_date = result_1[0]
        borrow_date_converted = datetime.strptime(borrow_date,"%Y-%m-%d")
        return_date_converted = datetime.strptime(return_date,"%Y-%m-%d")
        if return_date_converted >= borrow_date_converted:
            break
        else:
            print("The return date should be greater then or equal to borrow date")
            return False
    cursor.execute("UPDATE borrowing SET return_date = ? WHERE id = ?",(return_date,borrow_id,))
    connection.commit()
    cursor.execute("SELECT book_id FROM borrowing WHERE id = ?",(borrow_id,))
    result2 = cursor.fetchone()
    book_id = result2[0]
    return_book(book_id=book_id) 
    print("Book returned successfull")
    
def add_borrow():
    view_users()
    while True:
        user_id = input("Enter user ID: ")
        if user_id_validate(user_id = user_id):break
        else:
            print("INVALID USER ID")
            return False
    view_all_books()
    while True:
        book_id = input("Enter book ID: ")
        if book_id_validate(book_id= book_id):break
        else:
            print("INVALID BOOK ID")
            return False
    borrow_date = datetime.today()
    print(f"Borrow date is {date.today()}")
    if borrow(book_id=book_id):
        cursor.execute(
            "INSERT INTO borrowing (user_id, book_id, borrow_date, return_date) VALUES (?,?,?,?)",
            (user_id,book_id,borrow_date,None,)
        )
        connection.commit()
        print("borrow successfull!")
    else:
        print("No copies available for this book")        


        
# def add_borrow():
#     view_users()
#     while True:
#         user_id = input("Enter user ID: ")
#         if user_id_validate(user_id = user_id):break
#         else:
#             print("INVALID USER ID")
#             return False
#     view_all_books()
#     while True:
#         book_id = input("Enter book ID: ")
#         if book_id_validate(book_id= book_id):break
#         else:
#             print("INVALID BOOK ID")
#             return False
#     while True:
#         borrow_date = input("Please enter date in YYYY-MM-DD format: ")
#         if date_validate(date=borrow_date):
#             break
#         else:
#             print("Invalid date format")
#             return False
#     if borrow(book_id=book_id):
#         cursor.execute(
#             "INSERT INTO borrowing (user_id, book_id, borrow_date, return_date) VALUES (?,?,?,?)",
#             (user_id,book_id,borrow_date,None,)
#         )
#         connection.commit()
#         print("borrow successfull!")
#     else:
#         print("No copies available for this book") 