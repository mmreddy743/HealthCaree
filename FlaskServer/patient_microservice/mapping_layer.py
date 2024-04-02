from flask import jsonify
from extraction_layer import  accept_appointment

def map_accept_appointment(data):
    return accept_appointment(data)

def map_home():
    return jsonify({'Patient Microservice': 'Controls booking appointment'}), 200