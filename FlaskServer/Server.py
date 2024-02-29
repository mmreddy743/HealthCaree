"""
We have documented to use python 3.10.11 (you can also download this from the Microsoft Store with one click)
We are also using the following libraries:
    - flask 3.0.2
    - flask_login 0.6.3
    - Mysql - version TBD

Command to run this is: flask --app Server(or put relative/absolute path to the Server.py without the .py) run
"""

import json
import hashlib
from flask import Flask, request, jsonify
from flask_login import current_user, LoginManager,login_user, logout_user,login_required
import mysql.connector
from mysql.connector import Error
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
app.register_blueprint

#127.0.0.1:5000/login

@app.route('/login', methods=['GET'])
def login():
    info = json.loads(request.data)
    username = info.get('username')
    password = info.get('password')
    # hashlib.md5(password.encode()).hexdigest() == storedDBpassword 
    #Query the DB about the username, 
    #and then will compare if the password is equal to the stored password from the DB

    #if correct
    # return true response code 200, message something
    #if not
    # return false error response code 401, message somethign
    #user credintial check
        # login
        # or fail
        # .....
    
@app.route('/changePassword', methods=['GET', 'POST'])
def changePassword():
    info = json.loads(request.data)
    username = info.get('username')
    password = info.get('password')
    newPassword = info.get('newPassword')
    #DB Logic after
    #return true/false


app = Flask(__name__)
CORS(app)

# Database configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'raman',
    'database': 'Hospital-Website-DB'
}

# Connect to the database
def db_connection():
    try:
        conn = mysql.connector.connect(**db_config)
        return conn
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None
@app.route('/test-db')
def test_db():
    conn = db_connection()  # Use the existing db_connection function
    if conn:  # Check if the connection is not None
        try:
            if conn.is_connected():
                return jsonify({'message': 'Successfully connected to the database'}), 200
            else:
                return jsonify({'message': 'Failed to connect to the database'}), 500
        except Error as e:
            return jsonify({'message': f'Database connection error: {str(e)}'}), 500
        finally:
            if conn.is_connected():
                conn.close()
    else:
        return jsonify({'message': 'Database connection was not established'}), 500
@app.route('/ping', methods=['GET'])
def ping():
    return 'pong', 200

@app.route('/')
def home():
    return jsonify({'message': 'Welcome to the Flask API'}), 200
@app.route('/api/discharge', methods=['POST'])
def discharge_patient():
    data = request.json
    query = """
        INSERT INTO dischargesMMR (admission_id, discharge_date, notes)
        VALUES (%s, %s, %s)
    """
    try:
        conn = db_connection()
        if conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(query, (
                    data.get('admission_id'), 
                    data.get('discharge_date', None),  # Assuming this can be None
                    data.get('notes')
                ))
                conn.commit()
            return jsonify({'message': 'Patient Discharged successfully'}), 201
    except Error as e:
        print(f"Error inserting into database: {e}")
        return jsonify({'message': 'Error discharging patient from backend'}), 500

@app.route('/api/admissions', methods=['POST'])
def admit_patient():
    data = request.json
    query = """
        INSERT INTO admissionsMMR (patient_id, admission_date, discharge_date, reason, status)
        VALUES (%s, %s, %s, %s, %s)
    """
    try:
        conn = db_connection()
        if conn:
            with conn.cursor(dictionary=True) as cursor:
                cursor.execute(query, (
                    data.get('patientID'), 
                    data.get('admissionDate'), 
                    data.get('dischargeDate', None),  # Assuming this can be None
                    data.get('reason'), 
                    data.get('status')
                ))
                conn.commit()
            return jsonify({'message': 'Patient admitted successfully'}), 201
    except Error as e:
        print(f"Error inserting into database: {e}")
        return jsonify({'message': 'Error admitting patient from backend'}), 500
    
    finally:
        if conn:
            conn.close()

@app.route('/makeAppointment', methods=['POST'])
def makeAppointment():
    data = request.json
    appointment_date = data['date']  # Ensure the date is in 'YYYY-MM-DD' format
    appointment_time = data['time']  # Ensure the time is in 'HH:MM:SS' format
    doctor_name = data['doctor']

    query = """INSERT INTO appointments (appointment_date, appointment_time, doctor_name)
               VALUES (%s, %s, %s)"""
    try:
        conn = db_connection()
        if conn is not None:
            with conn.cursor() as cursor:
                cursor.execute(query, (appointment_date, appointment_time, doctor_name))
                conn.commit()
            return jsonify({'message': 'Appointment created successfully'}), 201
        else:
            return jsonify({'message': 'Database connection could not be established'}), 500
    except Error as e:
        if conn is not None:
            conn.rollback()
        print(f"Error inserting into database: {e}")
        return jsonify({'error': str(e)}), 500
    finally:
        if conn is not None:
            conn.close()

if __name__ == '__main__':
    app.run(debug=True)