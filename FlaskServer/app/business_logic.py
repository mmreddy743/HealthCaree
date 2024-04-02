from security_layer import hash_password, verify_password
from persistence import get_user_by_email, save_user, update_password
from flask import jsonify

def login_service(info, get_user_by_email):
    email = info.get('email')
    password = info.get('password')

    user = get_user_by_email(email)
    if user and verify_password(password, user[2]):  # Assuming password is the second column
        return jsonify({'message': 'Login successful', 'role': user[3]}), 200  # Adjust the index based on your table structure
    else:
        return jsonify({'message': 'Invalid credentials'}), 401

def register_service(info, get_user_by_email, save_user):
    email = info.get('email')
    password = info.get('password')
    firstName = info.get('firstName')
    lastName = info.get('lastName')
    phoneNumber = info.get('phoneNumber')
    role = info.get('role')
    securityQuestion = info.get('securityQuestion')
    securityAnswer = info.get('securityAnswer')

    user = get_user_by_email(email)
    if user:
        return jsonify({'message': 'Email already in use'}), 409

    hashed_password = hash_password(password)
    new_user = save_user(email, hashed_password, firstName, lastName, phoneNumber, role, securityQuestion, securityAnswer)
    return jsonify({'message': 'Registration successful'}), 201

def password_reset_service(info, get_user_by_email, update_password):
    email = info.get('email')
    newPassword = info.get('newPassword')
    securityQuestion = info.get('securityQuestion')
    securityAnswer = info.get('securityAnswer')

    user = get_user_by_email(email)
    # Assuming the security question and answer are at indices 6 and 7, respectively
    if user and user[7] == securityQuestion and user[8] == securityAnswer:
        hashed_password = hash_password(newPassword)
        update_password(email, hashed_password)
        return jsonify({'message': 'Password reset successful'}), 200
    else:
        return jsonify({'message': 'Invalid email, security question, or security answer'}), 401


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


def discharge_patient_service(data, discharge_patient):
    admission_id = data.get('admission_id')
    discharge_date = data.get('discharge_date')
    notes = data.get('notes')

    discharged = discharge_patient({
        'admission_id': admission_id,
        'discharge_date': discharge_date,
        'notes': notes
    })


    if discharged:
        return jsonify({'message': 'Patient discharged successfully'}), 201
    else:
        return jsonify({'message': 'Patient discharging patient'}), 500




