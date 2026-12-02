# for data validation
# validate or modify the value of a particular field
from pydantic import BaseModel, field_validator,EmailStr


class Student(BaseModel):
    name:str
    roll_no: int
    standard :int
    email : EmailStr 

# field validator for name to print in uppercase
    @field_validator("name")
    @classmethod
    def uppercase_name(cls,value):
        return value.upper()
    
# field validator == standard should be between 1 to 12
    @field_validator('standard')
    @classmethod
    def standard_range(cls, value):
        if(value<1 or value>12):
            raise ValueError("Class name should be between 1 to 12")
        return value

    # checks if mail as linkedin.com or abc.com
    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        domain = ['likedin.com' ,'abc.com']
        split_mail = value.split('@')[-1]

        if split_mail not in domain:
            raise ValueError("not a valid domain")

        return value

def update_student(student: Student):
    print(student.name)
    print(student.roll_no)
    print(student.standard)
    print(student.email)


student_info = {'name':'shraddha','roll_no':35,'standard':3,'email':'shraddha@gmail.com'}
student1= Student(**student_info)
update_student(student1)
