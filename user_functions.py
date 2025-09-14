from connection import *
import bcrypt
import re
import getpass

def view_users():
    cursor.execute(
        "SELECT id, name, email FROM users"
    )
    result = cursor.fetchall()
    print("\n Users List")
    print("-"*60)
    print(f"{'ID':<5} {'Name':<15} {'Email':<20}")
    print("-"*60)
    for row in result:
        id,name,email = row
        print(f"{id:<5} {name:<15} {email:<20}")
    
def delete_users():
    view_users()
    while True:
        try:
            user_id = int(input("Enter user id you want to delete: ").strip())
        except ValueError:
            print("Please enter a valid integer ID")
            continue
        cursor.execute("SELECT * FROM users WHERE id = ?",(user_id,))
        result = cursor.fetchone()
        if not result:
            print("ID does not exists !")
            return False
        choice =  input("Are you sure you want to delete this ID? (y/n): ").strip().lower()
        if choice == 'y':
            cursor.execute("DELETE FROM users WHERE id = ?",(user_id,))
            connection.commit()
            print(F"User with ID({user_id}) successfully deleted!")
            return True
        else:
            print("Book not deleted")
            return False
        
def update_users():
    while True:
        view_users()
        choice = input("What you want to update 'name' or 'email' ?: ").lower()
        if choice == "name":
            id_name = int(input("Enter id where you want to change name: "))
            cursor.execute(
                "SELECT id FROM users WHERE id = ?",(id_name,)
            )
            result = cursor.fetchone()
            if not result:
                print("Invalid ID enter a valid id!")
                continue
            new_name = input("Enter New Name: ") 
            cursor.execute( "UPDATE users SET name = ? WHERE id = ?",(new_name,id_name) ) 
            connection.commit() 
            print("Name update successfully") 
            break 
        elif choice == "email": 
            id_email = int(input("Enter id where you want to change the email: ")) 
            cursor.execute("SELECT id FROM users WHERE id = ?", (id_email,))
            result = cursor.fetchone()
            if not result:
                print("Invalid ID enter a valid id!")
                continue
            while True:
                new_email = input("Enter New email: ")
                if "@" not in new_email:
                    print("Please enter a valid email")
                    continue
                cursor.execute("SELECT * FROM users WHERE email = ?", (new_email,))
                if cursor.fetchone():
                    print("Email already exists, use another one")
                    continue
                break
            cursor.execute( "UPDATE users SET email = ? WHERE id = ?",(new_email,id_email) ) 
            connection.commit() 
            print("email update successfully") 
            break 
        else: 
            print("Invalid option chose (name/email)"); 


def user_registration():
    while True:
        name = input("Enter name: ")
        if name == "":
            print("Please enter name")
        else:
            break
    email = input ("Enter email: ")
    if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
        print("Invalid email format")
        return False
    cursor.execute(
        "SELECT * FROM users WHERE email = ?",(email,)
    )
    result = cursor.fetchone()
    if result:
        print("Email already exist use another email")
        return False
    while True:         
        password = input("Enter your password: ")
        if len(password) < 6:
            print("Password is to short")
        else:
            break
    hashed_pass = bcrypt.hashpw(password.encode('utf-8'),bcrypt.gensalt())
    cursor.execute(
        "INSERT INTO users (name,email,password) values (?,?,?)",(name,email,hashed_pass.decode('utf-8'),)
    )
    connection.commit()
    print(f"User {name} added successfully")


# def user_registration():
#     while True:
#         name = input("Enter name: ")
#         if name == "":
#             print("Please enter name")
#         else:
#             break

#     while True:
#         email = input ("Enter email: ")
#         if email.find("@") < 0:
#             print("Please enter a valid email")
#             continue
#         else:
#             cursor.execute(
#                 "SELECT * FROM users WHERE email = ?",(email,)
#             )
#             result = cursor.fetchone()
#             if result:
#                 print("Email already exist use another email")
#                 continue
#             else:
#                 break   
#     cursor.execute(
#         "INSERT INTO users (name,email) values (?,?)",(name,email)
#     )
#     connection.commit()
#     print(f"User {name} added successfully")    
# user_registration()
