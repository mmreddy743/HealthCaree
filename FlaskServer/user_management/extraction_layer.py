from business_logic import (
    login_service, register_service, password_reset_service,

)
from persistence import get_user_by_email, save_user, update_password
from utilities import validate_email, validate_password

def login(info):
    email = info.get('email')
    password = info.get('password')

    if not validate_email(email):
        return {'message': 'Invalid email format'}, 400

    if not validate_password(password):
        return {'message': 'Password must be at least 8 characters long and contain at least one uppercase letter, one lowercase letter, and one digit.'}, 400

    return login_service(info, get_user_by_email)

def register(info):
    email = info.get('email')
    password = info.get('password')

    if not validate_email(email):
        return {'message': 'Invalid email format'}, 400

    if not validate_password(password):
        return {'message': 'Password must be at least 8 characters long and contain at least one uppercase letter, one lowercase letter, and one digit.'}, 400

    return register_service(info, get_user_by_email, save_user)

def reset_password(info):
    email = info.get('email')
    newPassword = info.get('newPassword')

    if not validate_email(email):
        return {'message': 'Invalid email format'}, 400

    if not validate_password(newPassword):
        return {'message': 'Password must be at least 8 characters long and contain at least one uppercase letter, one lowercase letter, and one digit.'}, 400

    return password_reset_service(info, get_user_by_email, update_password)
