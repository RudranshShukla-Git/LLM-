from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class Student(BaseModel):
    
    # name: str
    name: str = 'rudransh'   
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(gt=0, lt=10, default=5, description='a decimal value representation the cgpa f the student')  #constraints
     
# new_student = {'name' : 'Rudransh'}
new_student = {'age':22, 'email':'rudranshshukla15@gmail.com', 'cgpa':8}

student = Student(**new_student)

# print(student)

student_dict = dict(student)

print(student_dict)
print(type(student_dict))

student_json = student.model_dump_json()
# print(student_json)
print(type(student_json))