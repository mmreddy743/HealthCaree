from flask import jsonify

def admit_patient_service(data, admit_patient):
    patient_id = data.get('patientID')
    admission_date = data.get('admissionDate')
    discharge_date = data.get('dischargeDate', None)
    reason = data.get('reason')
    status = data.get('status')

    admitted = admit_patient({
    'patient_id': patient_id, 
    'admission_date': admission_date, 
    'discharge_date': discharge_date, 
    'reason': reason, 
    'status': status
    })

    if admitted:
        return jsonify({'message': 'Patient admitted successfully'}), 201
    else:
        return jsonify({'message': 'Error admitting patient'}), 500


def discharge_patient_service(data, discharge_func):
    admission_id = data.get('admission_id')
    discharge_date = data.get('discharge_date')
    notes = data.get('notes')

    # Assuming `discharge_func` correctly handles the database operation
    discharged = discharge_func(admission_id, discharge_date, notes)

    if discharged:
        return jsonify({'message': 'Patient discharged successfully'}), 201
    else:
        return jsonify({'message': 'Error discharging patient'}), 500




