from connection import *
from borrow_return_functions import *

def user_main_menu(user_id):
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

