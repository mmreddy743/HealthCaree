from flask import jsonify
from extraction_layer import admit_patient, discharge_patient



def map_admit_patient(data):
    return admit_patient(data)

def map_discharge_patient(data):
    return discharge_patient(data)

def map_home():
    return jsonify({'message': 'Admin Microservice: Controls admitting and discharging patients'}), 200

