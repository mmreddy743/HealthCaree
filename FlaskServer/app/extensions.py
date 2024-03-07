from flask_cors import CORS
from flask_login import LoginManager

login_manager = LoginManager()

def init_extensions(app):
    CORS(app)
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        # Define user loader logic
        pass
