from flask import Flask, request, jsonify
from service_layer import (
    handle_patient_admission, handle_patient_discharge
)
from flask_cors import CORS
from mapping_layer import (
    map_admit_patient, map_discharge_patient, map_home
)

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return map_home()

@app.route('/api/admissions', methods=['POST'])
def admit_patient_route():
    data = request.json
    return map_admit_patient(data)

@app.route('/api/discharge', methods=['POST'])
def discharge_patient_route():
    data = request.json
    return map_discharge_patient(data)
