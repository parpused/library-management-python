from connection import *
import bcrypt
def login():
    email = input("Enter your email: ")
    cursor.execute(
        "SELECT email,password FROM users WHERE email = ?",
        (email,)
    )
    result = cursor.fetchone()
    if not result:
        return print("The email doesnot exists")
    email, db_password = result
    password = input("Enter your password: ")
    if bcrypt.checkpw(password.encode('utf-8'),db_password.encode('utf-8')):
       return print("Login successfull")
    else:
       return print("Invalid password")
