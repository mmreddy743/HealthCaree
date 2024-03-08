import json
import hashlib
from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
CORS(app)

# Database configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Myra@7743',
    'database': 'healthcaredata'
}

def db_connection():
    try:
        conn = mysql.connector.connect(
            host=db_config['host'],
            user=db_config['user'],
            password=db_config['password'],
            database=db_config['database'],
            auth_plugin='mysql_native_password'
        )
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
    



@app.route('/')
def home():
    return jsonify({'message': 'Welcome to the Flask API'}), 200









@app.route('/api/login', methods=['POST'])
def login():
    info = request.get_json()
    email = info.get('email')
    password = info.get('password')

    conn = db_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
                user_data = cursor.fetchone()

            if user_data and hashlib.md5(password.encode()).hexdigest() == user_data[2]:
                return jsonify({'message': 'Login successful', 'role': user_data[3]}), 200
            else:
                return jsonify({'message': 'Invalid credentials'}), 401
        finally:
            conn.close()
    else:
        return jsonify({'message': 'Failed to connect to the database'}), 500



@app.route('/api/register', methods=['POST'])
def register():
    info = request.get_json()
    email = info.get('email')
    password = info.get('password')
    firstName = info.get('firstName')
    lastName = info.get('lastName')
    phoneNumber = info.get('phoneNumber')
    role = info.get('role')  # Capture the role from the request
    securityQuestion = info.get('securityQuestion')
    securityAnswer = info.get('securityAnswer')

    conn = db_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
                if cursor.fetchone():
                    return jsonify({'message': 'Email already in use'}), 409

                hashed_password = hashlib.md5(password.encode()).hexdigest()
                # Include the role in the INSERT statement
                cursor.execute("""
                    INSERT INTO users (email, password, first_name, last_name, phone_number, role, security_question, security_answer) 
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    """, (email, hashed_password, firstName, lastName, phoneNumber, role, securityQuestion, securityAnswer))
                conn.commit()
                return jsonify({'message': 'Registration successful'}), 201
        except Error as e:
            return jsonify({'message': str(e)}), 500
        finally:
            conn.close()
    else:
        return jsonify({'message': 'Failed to connect to the database'}), 500




@app.route('/api/reset-password', methods=['POST'])
def forgot_password():
    info = request.get_json()
    email = info.get('email')
    newPassword = info.get('newPassword')
    securityQuestion = info.get('securityQuestion')
    securityAnswer = info.get('securityAnswer')

    conn = db_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM users WHERE email = %s AND security_question = %s AND security_answer = %s", (email, securityQuestion, securityAnswer))
                if cursor.fetchone():
                    hashed_password = hashlib.md5(newPassword.encode()).hexdigest()
                    cursor.execute("UPDATE users SET password = %s WHERE email = %s", (hashed_password, email))
                    conn.commit()
                    return jsonify({'message': 'Password reset successful'}), 200
                else:
                    return jsonify({'message': 'Invalid email, security question, or security answer'}), 401
        finally:
            conn.close()
    else:
        return jsonify({'message': 'Failed to connect to the database'}), 500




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

@app.route('/api/discharge', methods=['POST'])
def discharge_patient():
    data = request.json
    query = """
        INSERT INTO dischargesMMR (admission_id, discharge_date, notes)
        VALUES (%s, %s, %s)
    """
    # Assuming data is validated and sanitized correctly
    conn = db_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, (data['admission_id'], data['discharge_date'], data['notes']))
                conn.commit()
                return jsonify({'message': 'Patient discharged successfully'}), 201
        except Error as e:
            return jsonify({'message': f'Database error: {str(e)}'}), 500
        finally:
            conn.close()
    else:
        return jsonify({'message': 'Failed to connect to the database'}), 500

if __name__ == '__main__':
    app.run(debug=True)
