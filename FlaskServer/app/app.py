from flask import Flask
from .extensions import init_extensions
from .routes import init_routes
from .config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    init_extensions(app)
    init_routes(app)

    return app
