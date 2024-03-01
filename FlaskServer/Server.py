"""
We have documented to use python 3.10.11 (you can also download this from the Microsoft Store with one click)
We are also using the following libraries:
    - flask 3.0.2
    - flask_login 0.6.3
    - Mysql - version TBD

Command to run this is: flask --app Server(or put relative/absolute path to the Server.py without the .py) run
"""
""""
import json
import hashlib
from flask import Flask, request, jsonify
from flask_login import current_user, LoginManager,login_user, logout_user,login_required
import mysql.connector
from mysql.connector import Error
from flask_cors import CORS


app = Flask(__name__)
app.register_blueprint

#127.0.0.1:5000/login

@app.route('/login', methods=['POST'])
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
    user = User.query.filter_by(username=username).first()
    if user and hashlib.md5(password.encode()).hexdigest() == user.password:
        login_user(user)
        return jsonify({'message': 'Login successful'}), 200
    else:
        return jsonify({'message': 'Invalid credentials'}), 401
    
@app.route('/changePassword', methods=['GET', 'POST'])
def changePassword():
    info = json.loads(request.data)
    username = info.get('username')
    password = info.get('password')
    newPassword = info.get('newPassword')
    #DB Logic after
    #return true/false
    
    python3 -m flask --app Server run
"""
import json
import hashlib
import mysql.connector
from flask import Flask, request, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes


app = Flask(__name__)
app.secret_key = 'your_secret_key_here'
login_manager = LoginManager()
login_manager.init_app(app)

# MySQL database configuration
db = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="cubswin",
    database="hsproject"
)
cursor = db.cursor()

class User:
    def __init__(self, user_id, username, password):
        self.id = user_id
        self.username = username
        self.password = password

@login_manager.user_loader
def load_user(user_id):
    cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
    user_data = cursor.fetchone()
    if user_data:
        user = User(*user_data)
        return user
    return None

@app.route('/login', methods=['POST'])
def login():
    info = json.loads(request.data)
    username = info.get('username')
    password = info.get('password')

    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user_data = cursor.fetchone()
    if user_data and hashlib.md5(password.encode()).hexdigest() == user_data[2]:
        user = User(*user_data)
        login_user(user)
        return jsonify({'message': 'Login successful'}), 200
    else:
        return jsonify({'message': 'Invalid credentials'}), 401

@app.route('/register', methods=['POST'])
def register():
    info = json.loads(request.data)
    username = info.get('username')
    password = info.get('password')
    name = info.get('name')
    answer1 = info.get('answer1')
    answer2 = info.get('answer2')

    # Check if username already exists
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    existing_user = cursor.fetchone()
    if existing_user:
        return jsonify({'message': 'Username already taken'}), 400

    # Insert new user into the database
    hashed_password = hashlib.md5(password.encode()).hexdigest()
    cursor.execute("INSERT INTO users (username, password, name, answer1, answer2) VALUES (%s, %s, %s, %s, %s)",
                   (username, hashed_password, name, answer1, answer2))
    db.commit()

    return jsonify({'message': 'Registration successful'}), 200

@app.route('/changePassword', methods=['POST'])
@login_required
def changePassword():
    info = json.loads(request.data)
    username = info.get('username')
    password = info.get('password')
    new_password = info.get('newPassword')

    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user_data = cursor.fetchone()
    if user_data and hashlib.md5(password.encode()).hexdigest() == user_data[2]:
        cursor.execute("UPDATE users SET password = %s WHERE username = %s", (hashlib.md5(new_password.encode()).hexdigest(), username))
        db.commit()
        return jsonify({'message': 'Password changed successfully'}), 200
    else:
        return jsonify({'message': 'Invalid credentials'}), 401
    
@app.route('/checkUsername', methods=['POST'])
def checkUsername():
    app.logger.info("Here at top")
    info = json.loads(request.data)
    username = info.get('username')
    app.logger.info("Here")
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user_data = cursor.fetchone()
    if user_data:
        # Username exists, not available
        app.logger.info("False statement")
        return jsonify({'available': False}), 200
    else:
        # Username does not exist, available
        app.logger.info("True statement")
        return jsonify({'available': True}), 200
    
    
    
    
if __name__ == '__main__':
    app.run(debug=True)
