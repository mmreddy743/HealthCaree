from flask import jsonify
from extraction_layer import login, register, reset_password

def map_login(info):
    return login(info)

def map_register(info):
    return register(info)

def map_reset_password(info):
    return reset_password(info)

def map_home():
    return jsonify({'message': 'User Services: Login, Register, Reset Password'}), 200

def map_test_db():
    from data_layer import test_db_connection
    return test_db_connection()