from flask import Flask, jsonify, request
import mysql.connector
from mysql.connector import Error
from flask_cors import CORS

app = Flask(__name__)

CORS(app)


# Database Configuration
db_config = {
    'host': '127.0.0.1',
    'user': 'root',
    'password': 'Myra@7743',
    'database': 'healthcaredata'
}

# Establish database connection
def db_connection():
    try:
        conn = mysql.connector.connect(**db_config)
        if conn.is_connected():
            print("Connected successfully")
            return conn
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def get_patient_data(patient_id):
    conn = db_connection()
    if conn is None:
        return None
    try:
        cursor = conn.cursor(dictionary=True)
        query = """
        SELECT u.*, a.*, ap.*, p.*
        FROM users u
        LEFT JOIN addresses a ON u.user_id = a.user_id
        LEFT JOIN appointments ap ON u.user_id = ap.patient_id
        LEFT JOIN payments p ON u.user_id = p.patient_id
        WHERE u.user_id = %s AND u.role = 'patient'
        """
        cursor.execute(query, (patient_id,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        return row
    except Error as e:
        print(f"Error fetching patient data: {e}")
        return None



def patient_to_fhir(patient):
    if not patient:
        return {"resourceType": "Patient", "id": "unknown"}

    fhir_patient = {
        "resourceType": "Patient",
        "id": patient.get('user_id', 'unknown'),
        "identifier": [{"use": "official", "value": str(patient.get('user_id', 'unknown'))}],
        "active": True,
        "name": [{"use": "official", "family": patient.get('last_name', 'unknown'), "given": [patient.get('first_name', 'unknown')]}],
        "telecom": [{"system": "phone", "value": patient.get('phone_number', 'unknown'), "use": "mobile"}],
        "gender": patient.get('gender', 'unknown'),
        "birthDate": patient.get('birth_date', 'unknown').isoformat() if patient.get('birth_date') else 'unknown',
        "address": [{
            "use": patient.get('address_type', 'unknown'),
            "line": [patient.get('street', 'unknown')],
            "city": patient.get('city', 'unknown'),
            "state": patient.get('state', 'unknown'),
            "postalCode": patient.get('zip_code', 'unknown'),
            "country": patient.get('country', 'unknown')
        }],
        "appointment": [{
            "resourceType": "Appointment",
            "status": patient.get('appointment_status', 'unknown'),
            "description": patient.get('appointment_reason', 'unknown'),
            "start": patient.get('appointment_time', 'unknown').isoformat() if patient.get('appointment_time') else 'unknown',
        }] if patient.get('appointment_time') else [],
        "payment": [{
            "resourceType": "PaymentNotice",
            "status": patient.get('payment_status', 'unknown'),
            "payment": {
                "value": patient.get('amount', 'unknown'),
                "currency": "USD"
            },
            "date": patient.get('payment_date', 'unknown').isoformat() if patient.get('payment_date') else 'unknown',
        }] if patient.get('payment_date') else []
    }

    return fhir_patient



# Define API route to get patient data
@app.route('/api/patients/<patient_id>', methods=['GET'])
def api_get_patient(patient_id):
    patient_data = get_patient_data(patient_id)
    fhir_data = patient_to_fhir(patient_data)
    return jsonify(fhir_data)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
