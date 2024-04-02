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

