from pydantic import BaseModel
# from typing import Optional


class Student_model(BaseModel):
    id: int
    name: str 
    course: str
    email: str


class Employee_model(BaseModel):
    emp_id: int
    name : str 
    department: str 
    salary: int 
    mobile: str
    profile_pic: str

class Update_Employee(BaseModel):
    name: str | None = None 
    department: str | None = None
    salary : int | None = None
    mobile: str 

# class Update_Employee(BaseModel):
#     mobile: str
#     name: Optional[str] = None
#     department: Optional[str] = None
#     salary: Optional[float] = None