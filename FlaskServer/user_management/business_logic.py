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



