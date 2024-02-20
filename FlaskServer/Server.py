"""
We have documented to use python 3.10.11 (you can also download this from the Microsoft Store with one click)
We are also using the following libraries:
    - flask 3.0.2
    - flask_login 0.6.3
    - Mysql - version TBD

Command to run this is: flask --app Server(or put relative/absolute path to the Server.py without the .py) run
"""

import json
import hashlib
from flask import Flask, request, jsonify
from flask_login import current_user, LoginManager,login_user, logout_user,login_required



app = Flask(__name__)
app.register_blueprint

#127.0.0.1:5000/login

@app.route('/login', methods=['GET'])
def login():
    info = json.loads(request.data)
    username = info.get('username')
    password = info.get('password')
    # hashlib.md5(password.encode()).hexdigest() == storedDBpassword 
    #Query the DB about the username, 
    #and then will compare if the password is equal to the stored password from the DB

    #if correct
    # return true response code 200, message something
    #if not
    # return false error response code 401, message somethign
    #user credintial check
        # login
        # or fail
        # .....
    
@app.route('/changePassword', methods=['GET', 'POST'])
def changePassword():
    info = json.loads(request.data)
    username = info.get('username')
    password = info.get('password')
    newPassword = info.get('newPassword')
    #DB Logic after
    #return true/false