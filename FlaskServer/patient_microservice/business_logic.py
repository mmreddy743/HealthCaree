
from flask import jsonify


def book_appointment(data, accept_appointment):
    Doctor_id = data.get('Doctor_id')
    Slot = data.get('slot')


    # Assuming `discharge_func` correctly handles the database operation
    discharged = accept_appointment(Doctor_id, Slot)

    if discharged:
        return jsonify({'message': 'Appointment Booked'}), 201
    else:
        return jsonify({'message': 'Appointment not booked'}), 500




