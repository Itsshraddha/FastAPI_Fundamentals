from fastapi import FastAPI ,Path, HTTPException
import json

#  HTTP methods
# verb ---> Get - retrieve
#           post  - create
#           put - update
#           DELETE - delete

def load_data():
    with open("students.json") as f:
        data = json.load(f)
    return data

app = FastAPI()

@app.get("/")
def read_root():
    return {'message' :'Your Student Management API System'}

@app.get("/about/{a}")
def about_me(a:int):
    return {'message' : 'This is student management API system where information about student is stored so you can use it '}


@app.get("/view")
def view_info():
    data = load_data()
    return data

# to see a specific student info
# Using path parameter
@app.get("/student/{name}")
def student_info(name : str = Path(..., description="Name of student" , example='Ananya Sharama')):
    data = load_data()

    for student in data["students"]:
        if student["name"] == name:
            return student
    raise HTTPException(status_code=404, detail='Student not found')