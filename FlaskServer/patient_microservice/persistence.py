from data_layer import db_connection
from flask import jsonify


def accept_appointment(patient_id, Doctor_id, Slot):
    conn = db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            query = """
                UPDATE Appointment SET patient_id = %s WHERE Doctor_id = %s,  Slot = %s
            """
            cursor.execute(query, (patient_id, Doctor_id, Slot))
            conn.commit()
            return True
        finally:
            cursor.close()
            conn.close()
    return False
