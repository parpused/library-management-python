from connection import *
import bcrypt
from user_functions import *

def login():
    email = input("Enter your email: ")
    cursor.execute(
        "SELECT id, password FROM users WHERE email = ?",
        (email,)
    )
    result = cursor.fetchone()
    if not result:
        print("The email does not exists")
        return False
    user_id ,db_password = result
    password = input("Enter your password: ")
    if bcrypt.checkpw(password.encode('utf-8'),db_password.encode('utf-8')):
       print("Login successful !")
       return True, user_id
    else:
       print("Invalid password")
       return False
  
def sign_up():
    while True:
        choice = input("Do you already have an account? (y/n): ").lower()

        if choice == "y":
            return login()

        elif choice == "n":
            value = user_registration()
            if not value:  # registration failed
                print("Sign up failed, try again.")
                continue
            return login()

        else:
            print("Invalid choice, please enter (y/n).")
            continue

# def sign_up():
#     while True:
#         choice = input("Do you already have an account yes or no (y/n): ").lower()
#         if choice == "y":
#             return login()
#         elif choice != "n":
#             print("Invalid choice please enter (y/n)")
#             continue        
#         value = user_registration()
#         if not value:
#             print("Sign Up failed")
#             return False
#         return login()

