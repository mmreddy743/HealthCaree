from data_layer import db_connection
from flask import jsonify

def get_user_by_email(email):
    conn = db_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
                return cursor.fetchone()
        finally:
            conn.close()

def save_user(email, password, firstName, lastName, phoneNumber, role, securityQuestion, securityAnswer):
    conn = db_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO users (email, password, first_name, last_name, phone_number, role, security_question, security_answer)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    """, (email, password, firstName, lastName, phoneNumber, role, securityQuestion, securityAnswer))
                conn.commit()
                return True
        finally:
            conn.close()

def update_password(email, new_password):
    conn = db_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("UPDATE users SET password = %s WHERE email = %s", (new_password, email))
                conn.commit()
                return True
        finally:
            conn.close()

def admit_patient(patient_id, admission_date, discharge_date, reason, status):
    conn = db_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                query = """
                    INSERT INTO admissionsMMR (patient_id, admission_date, discharge_date, reason, status)
                    VALUES (%s, %s, %s, %s, %s)
                """
                cursor.execute(query, (patient_id, admission_date, discharge_date, reason, status))
                conn.commit()
                return True
        finally:
            conn.close()
    return False

def discharge_patient(admission_id, discharge_date, notes):
    conn = db_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                query = """
                    INSERT INTO dischargesMMR (admission_id, discharge_date, notes)
                    VALUES (%s, %s, %s)
                """
                cursor.execute(query, (admission_id, discharge_date, notes))
                conn.commit()
                return True
        finally:
            conn.close()
    return False