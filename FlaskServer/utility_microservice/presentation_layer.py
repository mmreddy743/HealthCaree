from flask import Flask, request, jsonify
from service_layer import (
 handle_test_db
)
from flask_cors import CORS
from mapping_layer import (
 map_home, map_test_db
)

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return map_home()

@app.route('/test-db')
def test_db_route():
    return map_test_db()