from flask import jsonify

def handle_error(e):
    return jsonify({'message': str(e)}), 500