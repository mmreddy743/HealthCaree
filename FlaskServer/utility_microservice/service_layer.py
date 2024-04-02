
from error_handling import handle_error
from data_layer import test_db_connection

def handle_test_db():
    try:
        return test_db_connection()
    except Exception as e:
        return handle_error(e)