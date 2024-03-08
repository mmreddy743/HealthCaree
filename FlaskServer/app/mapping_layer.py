from flask import jsonify
from extraction_layer import login, register, reset_password, admit_patient, discharge_patient

def map_login(info):
    return login(info)

def map_register(info):
    return register(info)

def map_reset_password(info):
    return reset_password(info)

def map_admit_patient(data):
    return admit_patient(data)

def map_discharge_patient(data):
    return discharge_patient(data)

def map_home():
    return jsonify({'message': 'Welcome to the Flask API'}), 200

def map_test_db():
    from data_layer import test_db_connection
    return test_db_connection()