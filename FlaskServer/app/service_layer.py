from business_logic import (
    login_service, register_service, password_reset_service,
    admit_patient_service, discharge_patient_service
)
from persistence import (
    get_user_by_email, save_user, update_password,
    admit_patient, discharge_patient
)
from error_handling import handle_error
from data_layer import test_db_connection

def handle_login(info):
    try:
        return login_service(info, get_user_by_email)
    except Exception as e:
        return handle_error(e)

def handle_registration(info):
    try:
        return register_service(info, get_user_by_email, save_user)
    except Exception as e:
        return handle_error(e)

def handle_password_reset(info):
    try:
        return password_reset_service(info, get_user_by_email, update_password)
    except Exception as e:
        return handle_error(e)

def handle_patient_admission(data):
    try:
        return admit_patient_service(data, admit_patient)
    except Exception as e:
        return handle_error(e)

def handle_patient_discharge(data):
    try:
        return discharge_patient_service(data, discharge_patient)
    except Exception as e:
        return handle_error(e)

def handle_test_db():
    try:
        return test_db_connection()
    except Exception as e:
        return handle_error(e)