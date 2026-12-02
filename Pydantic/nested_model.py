#  we use another model as field in another model 

from pydantic import BaseModel

class Address(BaseModel):
    city:str
    state:str
    pin_code:int

class Student(BaseModel):
    name:str
    age:int
    address:Address

address = {'city':"Lucknow",'state':'UP',"pin_code":241123}
address1= Address(**address)

student = {'name':'Shraddha','age':21,'address':address1}
student1 = Student(**student)

print(student1)
