from flask import jsonify



def map_home():
    return jsonify({'Utility Microservice': 'Checks if Database connection works or not'}), 200

def map_test_db():
    from data_layer import test_db_connection
    return test_db_connection()