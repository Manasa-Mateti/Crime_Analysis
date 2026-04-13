from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np

app = FastAPI()

model = pickle.load(open('crime_model.pkl', 'rb'))
weapon_encoder = pickle.load(open('weapon_encoder.pkl', 'rb'))
location_encoder = pickle.load(open('location_encoder.pkl', 'rb'))
time_encoder = pickle.load(open('time_encoder.pkl', 'rb'))
finger_encoder = pickle.load(open('finger_encoder.pkl', 'rb'))
crime_encoder = pickle.load(open('crime_encoder.pkl', 'rb'))

class CrimeData(BaseModel):
    weapon: int
    location: int
    time: int
    fingerprint: int

@app.get("/")
def home():
    return {"message": "Forensic Crime Prediction API!"}

@app.post("/predict")
def predict_crime(data: CrimeData):
    input_data = np.array([[data.weapon, data.location, data.time, data.fingerprint]])
    prediction = model.predict(input_data)
    crime_label = crime_encoder.inverse_transform(prediction)

    return {"predicted_crime_type": crime_label[0]}