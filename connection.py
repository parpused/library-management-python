import pyodbc

connection = pyodbc.connect(
    'Driver={SQL Server};'
    'Server=DESKTOP-7UJ3272\\SQLEXPRESS;'
    'Database=Library_Management;'
    'Trusted_Connection=yes;'
)

cursor = connection.cursor()