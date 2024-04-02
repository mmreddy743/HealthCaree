from business_logic import (
    book_appointment
)
from persistence import (
 accept_appointment
)
from error_handling import handle_error


def handle_accept_appointment(data):
    try:
        return accept_appointment(data, accept_appointment)
    except Exception as e:
        return handle_error(e)