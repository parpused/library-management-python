from connection import *
from book_functions import *
from user_functions import *
from borrow_return_functions import *
from login_signup_functions import *

print("Do you want to \n1. Login \n2. SignUp")
while True:
    authentication = int(input("Enter you choice: "))
    if authentication < 1 or authentication > 2:
        print("Invalid choice try again")
        continue
    else:
        break  

if authentication == 1:
    flag, user_id = login()
    if flag:
        while True:
            print("1. Borrow Books \n2. Return Books \n3. Exit")
            choice = int(input("Enter your choice: "))
            if choice == 1:
                borrow(user_id= user_id)
            elif choice == 2:
                update_return(user_id)
            elif choice == 3:
                print("Exiting !")
                break
            else: 
                print("Invalid choice")
        connection.close()
    else:
        print("Login failed")
elif authentication == 2:
    is_sign_up = sign_up()
    if is_sign_up[0] == True and is_sign_up[1] == None:
        flag,user_id =  login()
        if flag:
            while True:
                print("1. Borrow Books \n2. Return Books \n3. Exit")
                choice = int(input("Enter your choice: "))
                if choice == 1:
                    borrow(user_id= user_id)
                elif choice == 2:
                    update_return(user_id)
                elif choice == 3:
                    print("Exiting !")
                    break
                else: 
                    print("Invalid choice")
            connection.close()
        else:
            print("Login failed")
    else:
        user_id = is_sign_up[1]
        while True:
            print("1. Borrow Books \n2. Return Books \n3. Exit")
            choice = int(input("Enter your choice: "))
            if choice == 1:
                borrow(user_id= user_id)
            elif choice == 2:
                update_return(user_id)
            elif choice == 3:
                print("Exiting !")
                break
            else: 
                print("Invalid choice")
        connection.close()
else:
    print("Invalid choice")








# while True:
#     print("Library Management System")
#     print("-"*40)
#     print("1. Manage Books \n2. Manage Users \n3. Borrow Books \n4. Return Books \n5. View Borrowing Records \n6. Exit" )

#     choice = int(input("Enter choise number: "))

#     if choice > 0 and choice <= 6:
#         if choice == 1:
#             print("1. Add a new book \n2. View all books \n3. Delete a book")
#             choice1 = int(input("Enter choice number: "))
#             if choice1 > 0 and choice1 <=3:
#                 if choice1 == 1:
#                     add_books()
#                 elif choice1 == 2:
#                     view_all_books()
#                 elif choice1 == 3:
#                     delete_book()
#             else:
#                 print("Invalid choice")
#         elif choice == 2:
#             print("1. Add new user \n2. View all users \n3. Update user \n4. Delete user")
#             choice2 = int(input("Enter choice number: "))
#             if choice2 == 1:
#                 add_users()
#             elif choice2 == 2:
#                 view_users()
#             elif choice2 == 3:
#                 update_users()
#             elif choice2 == 4:
#                 delete_users()
#                 print("Invalid choice")
#         elif choice == 3:
#             add_borrow()
#         elif choice == 4:
#             update_return()
#         elif choice == 5:
#             view_all_borrowing()
#         else:
#             print("Exiting!")
#             connection.close()
#             break
#     else:
#         print("Invalid choice")
#     choice3 = input("Do you want to continue (y/n): ").lower()
#     if choice3 == "n":
#         break