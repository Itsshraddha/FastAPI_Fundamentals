from pydantic import BaseModel,EmailStr,field_validator, model_validator,Field,computed_field
from typing import List , Dict,Annotated

class Student(BaseModel):

    name:str
    age:int
    mail:EmailStr
    weight:float #kg
    height:float #mtr
    contact_address : Dict[str,float]

#  if children ages btw 5 to 10 check if they have emergency local guardian number
    @model_validator(mode='after')
    def Local_guradian(cls,model):
        if(model.age<10 and 'guardian' not in model.contact_address):
            raise ValueError('student below 10 should have loacal guardian contact')
        return model
    # calculate BMI using weight and height
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi



def update_student(student: Student):
    print(student.name)
    print(student.age)
    print(student.mail)
    print(student.contact_address)
    print("BMI: ",student.bmi)
    print("Updated...")

student_info = {'name':'Shraddha','age':6,'mail':'abc@gmail.com','weight':84,'height':1.75,'contact_address':{'Father':22,'mother':31,'guardian':76}}

student1 = Student(**student_info)
update_student(student1)