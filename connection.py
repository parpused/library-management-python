import pyodbc

connection = pyodbc.connect(
    'Driver={SQL Server};'
    'Server=DESKTOP-7UJ3272\\SQLEXPRESS;'
    'Database=library_management_2;'
    'Trusted_Connection=yes;'
)

cursor = connection.cursor()