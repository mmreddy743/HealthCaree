from flask import Flask, request, jsonify
from service_layer import (
    handle_accept_appointment
)
from flask_cors import CORS
from mapping_layer import (
    map_accept_appointment, map_home
)

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return map_home()

@app.route('/api/login', methods=['POST'])
def appointment_booking_route():
    info = request.get_json()
    return map_accept_appointment(info)

