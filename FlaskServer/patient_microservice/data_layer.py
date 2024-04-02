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
            database=db_config['database']
        )
        return conn
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

