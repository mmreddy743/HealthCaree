from flask import Flask, request, jsonify
from service_layer import (
    handle_login, handle_registration, handle_password_reset,
    handle_patient_admission, handle_patient_discharge, handle_test_db
)
from flask_cors import CORS
from mapping_layer import (
    map_login, map_register, map_reset_password,
    map_admit_patient, map_discharge_patient, map_home, map_test_db
)

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return map_home()

@app.route('/api/login', methods=['POST'])
def login_route():
    info = request.get_json()
    return map_login(info)

@app.route('/api/register', methods=['POST'])
def register_route():
    info = request.get_json()
    return map_register(info)

@app.route('/api/reset-password', methods=['POST'])
def forgot_password_route():
    info = request.get_json()
    return map_reset_password(info)

@app.route('/api/admissions', methods=['POST'])
def admit_patient_route():
    data = request.json
    return map_admit_patient(data)

@app.route('/api/discharge', methods=['POST'])
def discharge_patient_route():
    data = request.json
    return map_discharge_patient(data)

@app.route('/test-db')
def test_db_route():
    return map_test_db()