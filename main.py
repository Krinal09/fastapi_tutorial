from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def read_root():
    return {"Message": "Hello World Good"}

@app.get("/greet")
def greet():
    return {"Message": "Hello Simple API"}

@app.get("/greet/{name}")
def greet_name(name: str, age: Optional[int] = None):
    return {"Message": f"Hello {name} and age is {age}!"}

class Student(BaseModel):
    name: str
    age: int
    roll_number: int
    grade: str

@app.post("/create-student") 
def create_student(student: Student):
    return {
        "Message": "Student created successfully",
        "Student Details": {
            "Name": student.name,
            "Age": student.age,
            "Roll Number": student.roll_number,
            "Grade": student.grade
        }
    }