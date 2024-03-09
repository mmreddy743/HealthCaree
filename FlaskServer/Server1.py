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
import mysql.connector
from flask import Flask, request, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required
from flask_cors import CORS
from mysql.connector import error

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes


app.secret_key = 'your_secret_key_here'

login_manager = LoginManager()
login_manager.init_app(app)

# MySQL database configuration
db = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="cubswin",
    database="hsproject"
)
cursor = db.cursor()

class User:
    def __init__(self, user_id, username, password):
        self.id = user_id
        self.username = username
        self.password = password

@login_manager.user_loader
def load_user(user_id):
    cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
    user_data = cursor.fetchone()
    if user_data:
        user = User(*user_data)
        return user
    return None

@app.route('/login', methods=['POST'])
def login():
    info = json.loads(request.data)
    username = info.get('username')
    password = info.get('password')

    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user_data = cursor.fetchone()
    if user_data and hashlib.md5(password.encode()).hexdigest() == user_data[2]:
        user = User(*user_data)
        login_user(user)
        return jsonify({'message': 'Login successful'}), 200
    else:
        return jsonify({'message': 'Invalid credentials'}), 401

@app.route('/register', methods=['POST'])
def register():
    info = json.loads(request.data)
    username = info.get('username')
    password = info.get('password')
    name = info.get('name')
    answer1 = info.get('answer1')
    answer2 = info.get('answer2')

    # Check if username already exists
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    existing_user = cursor.fetchone()
    if existing_user:
        return jsonify({'message': 'Username already taken'}), 400

    # Insert new user into the database
    hashed_password = hashlib.md5(password.encode()).hexdigest()
    cursor.execute("INSERT INTO users (username, password, name, answer1, answer2) VALUES (%s, %s, %s, %s, %s)",
                   (username, hashed_password, name, answer1, answer2))
    db.commit()

    return jsonify({'message': 'Registration successful'}), 200

@app.route('/changePassword', methods=['POST'])
@login_required
def changePassword():
    info = json.loads(request.data)
    username = info.get('username')
    password = info.get('password')
    new_password = info.get('newPassword')

    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user_data = cursor.fetchone()
    if user_data and hashlib.md5(password.encode()).hexdigest() == user_data[2]:
        cursor.execute("UPDATE users SET password = %s WHERE username = %s", (hashlib.md5(new_password.encode()).hexdigest(), username))
        db.commit()
        return jsonify({'message': 'Password changed successfully'}), 200
    else:
        return jsonify({'message': 'Invalid credentials'}), 401
    
@app.route('/checkUsername', methods=['POST'])
def checkUsername():
    app.logger.info("Here at top")
    info = json.loads(request.data)
    username = info.get('username')
    app.logger.info("Here")
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user_data = cursor.fetchone()
    if user_data:
        # Username exists, not available
        app.logger.info("False statement")
        return jsonify({'available': False}), 200
    else:
        # Username does not exist, available
        app.logger.info("True statement")
        return jsonify({'available': True}), 200
    
    
# Database configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Myra@7743',
    'database': 'healthcaredata'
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


if __name__ == '__main__':
    app.run(debug=True)

