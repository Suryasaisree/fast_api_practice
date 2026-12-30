import os
from dotenv import load_dotenv
import psycopg2

# Load environment variables
load_dotenv()

connection = psycopg2.connect(
        host=os.getenv("HOST"),
        password=os.getenv("PASSWORD"),
        user=os.getenv("USER"),
        database=os.getenv("DATABASE"),
        port=os.getenv("PORT")
    )



print("Connected to cloud")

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

# cursor.execute("alter table employees rename column mobile to mob")
# cursor.execute("alter table employees add column profile_pic varchar(200)")

# connection.commit()
# print("table updated")


# print("Employees table created successfully")

# cursor.close()
# connection.close()

