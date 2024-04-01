from business_logic import (
    login_service, register_service, password_reset_service,
    admit_patient_service, discharge_patient_service
)
from persistence import get_user_by_email, save_user, update_password
from utilities import validate_email, validate_password

def login(info):
    email = info.get('email')
    password = info.get('password')

    if not validate_email(email):
        return {'message': 'Invalid email format'}, 400

    if not validate_password(password):
        return {'message': 'Password must be at least 8 characters long and contain at least one uppercase letter, one lowercase letter, and one digit.'}, 400

    return login_service(info, get_user_by_email)

def register(info):
    email = info.get('email')
    password = info.get('password')

    if not validate_email(email):
        return {'message': 'Invalid email format'}, 400

    if not validate_password(password):
        return {'message': 'Password must be at least 8 characters long and contain at least one uppercase letter, one lowercase letter, and one digit.'}, 400

    return register_service(info, get_user_by_email, save_user)

def reset_password(info):
    email = info.get('email')
    newPassword = info.get('newPassword')

    if not validate_email(email):
        return {'message': 'Invalid email format'}, 400

    if not validate_password(newPassword):
        return {'message': 'Password must be at least 8 characters long and contain at least one uppercase letter, one lowercase letter, and one digit.'}, 400

    return password_reset_service(info, get_user_by_email, update_password)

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