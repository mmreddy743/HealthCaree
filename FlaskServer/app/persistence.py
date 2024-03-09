from data_layer import db_connection
from flask import jsonify



def get_user_by_email(email):
    conn = db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

def save_user(email, password, firstName, lastName, phoneNumber, role, securityQuestion, securityAnswer):
    conn = db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO users (email, password, first_name, last_name, phone_number, role, security_question, security_answer)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """, (email, password, firstName, lastName, phoneNumber, role, securityQuestion, securityAnswer))
            conn.commit()
            return True
        finally:
            cursor.close()
            conn.close()

def update_password(email, new_password):
    conn = db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("UPDATE users SET password = %s WHERE email = %s", (new_password, email))
            conn.commit()
            return True
        finally:
            cursor.close()
            conn.close()

def admit_patient(patient_id, admission_date, discharge_date, reason, status):
    conn = db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            query = """
                INSERT INTO admissionsMMR (patient_id, admission_date, discharge_date, reason, status)
                VALUES (%s, %s, %s, %s, %s)
            """
            cursor.execute(query, (patient_id, admission_date, discharge_date, reason, status))
            conn.commit()
            return True
        finally:
            cursor.close()
            conn.close()
    return False

def discharge_patient(admission_id, discharge_date, notes):
    conn = db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            query = """
                UPDATE admissionsMMR SET discharge_date = %s, notes = %s WHERE admission_id = %s
            """
            cursor.execute(query, (discharge_date, notes, admission_id))
            conn.commit()
            return True
        finally:
            cursor.close()
            conn.close()
    return False
