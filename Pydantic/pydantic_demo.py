from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List , Dict,Annotated

class Student(BaseModel):

    name:Annotated[str,Field(title='Name Of the Student', max_length=50)]
    age:int= Field(gt=15,lt=30,strict=True)
    mail:EmailStr
    gender:str
    course:str
    github:AnyUrl
    subject:List[str] = Field(max_length=5)
    marks: Annotated[Dict[str,float],Field(lt=100)]


def update_student(student: Student):
    print(student.name)
    print(student.age)
    print(student.mail)
    print(student.gender)
    print(student.course)
    print(student.github)
    print(student.subject)
    print(student.marks)
    print("Updated...")

student_info = {'name':'Shraddha','age':21,'mail':'abc@gmail.com','gender':'Female','course':'Btech','github':'https://google.com','subject': ['DSA','OOPS','AI'], 'marks': {'DAA':14,'AI':15,'OOPS':14}}

student1 = Student(**student_info)
update_student(student1)