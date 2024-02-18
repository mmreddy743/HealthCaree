"""
We have documented to use python 3.10.11 (you can also download this from the Microsoft Store with one click)
We are also using the following libraries:
    - flask 3.0.2
    - flask_login 0.6.3
    - Mysql - version TBD

Command to run this is: flask --app Server(or put relative/absolute path to the Server.py without the .py) run

Updates:
    - 02/07/2024: Created the server file       Jin Cho
    - 02/07/2024: Created the database          Jin Cho
"""

import json
import hashlib
from flask import Flask, request, jsonify
from flask_login import current_user, LoginManager,login_user, logout_user,login_required

app = Flask(__name__)

@app.route('/login', methods=['GET', 'POST'])
def login():
    info = json.loads(request.data)
    username = info.get('username')
    password = info.get('password')
    
    #user credintial check
        # login
        # or fail
        # .....