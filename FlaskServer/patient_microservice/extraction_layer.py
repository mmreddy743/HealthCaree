from business_logic import (
    book_appointment
)



def accept_appointment(data):
    Doctor_id = data.get('Doctor_id')
    Slot = data.get('Slot')
    notes = data.get('notes')

    if not Doctor_id or not Slot or not notes:
        return {'message': 'Missing required fields'}, 400

    return book_appointment(data, accept_appointment)