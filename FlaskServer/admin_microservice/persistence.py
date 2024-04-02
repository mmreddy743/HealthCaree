from data_layer import db_connection
from flask import jsonify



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
