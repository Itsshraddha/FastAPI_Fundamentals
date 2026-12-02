from fastapi import FastAPI,HTTPException
from pydantic import BaseModel, Field , computed_field
from typing import Annotated, Literal ,Optional
from fastapi.responses import JSONResponse
import json

app = FastAPI()

# request body : It is the portion of an HTTP request that contains data sent by the client sent to the server,
# It is typically used in HTTP methos such as POST, or PUT to transmit structured data(ex: json) for the purpose of creating or updating resources on the server
# client -------> server
#         (post)

#  POST /patients – Add a new patient

class Patient(BaseModel):
    id:Annotated[str,Field(...,description='ID of the Patient', examples=["101"])]
    name:Annotated[str,Field(...,description='Name of the Patient')] 
    gender: Annotated[str,Literal['Male,Female','others'], Field(...,description='Gender of the patient')]
    age: Annotated[int,Field(...,gt=0,lt=120,description="Age of the patient")] 
    blood_group: Annotated[str,Field(...,description='Blood group of the patient')] 
    weight:Annotated[int,Field(...,gt=0,description="weight of the patient")] 
    height:Annotated[float,Field(...,gt=0,description="Height of the patient")]
    city:Annotated[str,Field(...,description='City where the patient is living')] 
    phone:Annotated[str, Field(...,description='Phone number of the patient')] 
    disease:Annotated[str,Field(...,description='Name of the disease')] 

    @computed_field
    @property
    def bmi(self)-> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi
    
# PUT request Pydantic object
class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    gender: Annotated[Optional[Literal['Male', 'Female', 'others']], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0, lt=120)]
    blood_group: Annotated[Optional[str], Field(default=None)]
    weight: Annotated[Optional[int], Field(default=None, gt=0)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    city: Annotated[Optional[str], Field(default=None)]
    phone: Annotated[Optional[str], Field(default=None)]
    disease: Annotated[Optional[str], Field(default=None)]


# loading the data
def load_data():
    with open("patient.json",'r') as f:
        data = json.load(f)
    return data

def save_data(data):
    with open("patient.json",'w') as f:
        json.dump(data,f)


# endpoints
@app.get("/")
def read_root():
    return {'message' :'Your Patient Management API System'}

@app.get("/about/{a}")
def about_me(a:int):
    return {'message' : 'This is Patient management API system where information about Patient is stored so you can use it '}


@app.post('/create')
def create_patient(patient:Patient):
    # load data
    data = load_data()
    # check if patient already exists
    if patient.id in data:
        raise HTTPException(status_code=400,detail='Patient already exists')

    # converts pydantic object into dictionory - model_dump
    #  new patient add to datbase
    data[patient.id] = patient.model_dump(exclude=['id'])

    # save into json file
    save_data(data)

    return JSONResponse(status_code=201,content={'message':'Patient created successfully'})


# endpoint for updating patient data using PUT request
@app.put('/edit/{patient_id}')
def patient_update(patient_id:str,patient_update:PatientUpdate):

    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404 ,detail="Patient NOT Found")

    existing_patient_data = data[patient_id]

    patient_updated_info = patient_update.model_dump(exclude_unset=True)

    for key , value in patient_updated_info.items():
        existing_patient_data[key] = value

    # converting existing patient data inot pydantic object so it can calculate bmi also
    existing_patient_data['id'] = patient_id
    
    pydantic_patient_object = Patient(**existing_patient_data)

    # converting again pydantic object into dictionary
    existing_patient_data = pydantic_patient_object.model_dump(exclude='id')

    # add this dict to data
    data[patient_id] = existing_patient_data
    # save data
    save_data(data)

    return JSONResponse(status_code=200, content={"message":"Patient Update successfully"})


# endpoint to create 
@app.delete('/delete/{patient_id}')
def delete_patient(patient_id:str):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404,detail='Patient not Found')

    del data[patient_id]

    save_data(data)

    return JSONResponse(status_code=200, content={'message':'Patient Deleted successfully'})