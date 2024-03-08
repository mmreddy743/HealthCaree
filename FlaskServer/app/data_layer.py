import mysql.connector
from mysql.connector import Error
from configuration import db_config
from flask import jsonify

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

def test_db_connection():
    conn = db_connection()
    if conn:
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