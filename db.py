# import mysql.connector

# def get_connection():
#     connection = mysql.connector.connect(
#     host = "localhost",
#     password = "Sqluser@9493",
#     user = "root",
#     database = "api_db",
#     port = 3306
#     )
#     return connection

# cursor = connection.cursor()
# cursor.execute("select * from employees")
# rows = cursor.fetchall()
# print(rows)
# print("executed")


import os
from dotenv import load_dotenv
import psycopg2

# Load environment variables
load_dotenv()

def get_connection():
    connection = psycopg2.connect(
        host=os.getenv("HOST"),
        password=os.getenv("PASSWORD"),
        user=os.getenv("USER"),
        database=os.getenv("DATABASE"),
        port=os.getenv("PORT")
    )

    return connection

print("Connected to DB cloud")


# connection = get_connection()
# cursor = connection.cursor()

# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS employees (
#         emp_id INTEGER NOT NULL,
#         name VARCHAR(100) NOT NULL,
#         department VARCHAR(100) NOT NULL,
#         salary NUMERIC(10,2) NOT NULL,
#         mobile VARCHAR(15) PRIMARY KEY
#     )
# """)

# connection.commit()


# print("Employees table created successfully")

# cursor.close()
# connection.close()

