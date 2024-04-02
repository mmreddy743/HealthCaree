from business_logic import (
    admit_patient_service, discharge_patient_service
)


def admit_patient(data):
    patient_id = data.get('patientID')
    admission_date = data.get('admissionDate')
    discharge_date = data.get('dischargeDate', None)
    reason = data.get('reason')
    status = data.get('status')

    if not patient_id or not admission_date or not reason or not status:
        return {'message': 'Missing required fields'}, 400

    return admit_patient_service(data, admit_patient)

def discharge_patient(data):
    admission_id = data.get('admission_id')
    discharge_date = data.get('discharge_date')
    notes = data.get('notes')

    if not admission_id or not discharge_date or not notes:
        return {'message': 'Missing required fields'}, 400

    return discharge_patient_service(data, discharge_patient)