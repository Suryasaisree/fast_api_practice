from fastapi import FastAPI

from db import get_connection

from schema import Employee_model, Update_Employee

app = FastAPI()

@app.get("/")
def default():
    return {"msg":"Welcome to Employee Management App!"}

@app.get("/all_employees")
def all_employees():
    connection = get_connection()
    cursor= connection.cursor()
    try:
        cursor.execute("select * from employees")
        data = cursor.fetchall()
        return {"msg":"all employees","Employees": data}
    finally:
        cursor.close()
        connection.close()
    

@app.post("/add_employees")
def add_employee(emp: Employee_model):
    connection = get_connection()
    cursor = connection.cursor()
    try:
        emp = dict(emp)
        cursor.execute("insert into employees values (%s,%s,%s,%s,%s)",[emp["emp_id"],emp["name"],emp["department"],emp["salary"],emp["mobile"]])
        connection.commit()
        return {"msg":"employee created","data": emp}
    finally:
        cursor.close()
        connection.close()

@app.patch("/update_employees")
def update_employee(emp: Update_Employee):
    connection = get_connection()
    cursor = connection.cursor()
    try:
        emp = emp.model_dump(exclude_unset=True)
        if "salary" in emp:
            cursor.execute("update employees set salary = %s where mobile = %s",[emp["salary"],emp["mobile"]])
        if "department" in emp:
            cursor.execute("update employees set department = %s where mobile = %s",[emp["department"],emp["mobile"]])
        if "name" in emp:
            cursor.execute("update employees set name = %s where mobile = %s", [emp["name"], emp["mobile"]])

        connection.commit()
        return {"msg":"employee updated successfully", "data": emp}
    finally:
        cursor.close()
        connection.close()

@app.delete("/delete_employees/{mobile}")
def delete_employee(mobile: str):

    connection = get_connection()
    cursor = connection.cursor()
    try:
        cursor.execute(
            "delete from employees where mobile = %s",[mobile]
        )
        connection.commit()
        return {"msg": "Employee deleted successfully"}
    finally:
        cursor.close()
        connection.close()



