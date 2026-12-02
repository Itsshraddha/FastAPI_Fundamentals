
from fastapi import FastAPI
from pydantic import BaseModel, Field, computed_field
from typing import Literal, Annotated
import pandas as pd
import joblib

# Load the trained machine learning model
model = joblib.load("model.pkl")

app = FastAPI(title="Diabetes Prediction API")


# Pydantic model for validating user input
class UserInput(BaseModel):

    gender: Literal["Female", "Male", "Other"]

    age: Annotated[int, Field(gt=0, lt=120)]

    weight: Annotated[float, Field(gt=0, description="Weight in kg")]

    height: Annotated[float, Field(gt=0, lt=2.5, description="Height in meters")]

    hypertension: Literal[0, 1]

    heart_disease: Literal[0, 1]

    smoking_history: Literal[
        "never",
        "No Info",
        "current",
        "former",
        "ever",
        "not current"
    ]

    HbA1c_level: Annotated[float, Field(gt=0)]

    blood_glucose_level: Annotated[int, Field(gt=0)]


    # Calculate BMI automatically
    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)


# Home route
@app.get("/")
def read_root():
    return {
        "message": "Welcome to Diabetes Prediction API"
    }


# Prediction route
@app.post("/predict")
def model_predict(data: UserInput):

    # Prepare input data in the same format as training data
    input_data = pd.DataFrame([{
        "gender": data.gender,
        "age": data.age,
        "hypertension": data.hypertension,
        "heart_disease": data.heart_disease,
        "smoking_history": data.smoking_history,
        "bmi": data.bmi,
        "HbA1c_level": data.HbA1c_level,
        "blood_glucose_level": data.blood_glucose_level
    }])

    # Make prediction
    prediction = model.predict(input_data)[0]

    # Return prediction
    result = "Diabetes Detected" if prediction == 1 else "No Diabetes Detected"

    return {
        "prediction": int(prediction),
        "result": result,
        "calculated_bmi": data.bmi
    }
