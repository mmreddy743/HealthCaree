from business_logic import (
    admit_patient_service, discharge_patient_service
)
from persistence import (
    admit_patient, discharge_patient
)
from error_handling import handle_error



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

