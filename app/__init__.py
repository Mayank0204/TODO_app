from datetime import datetime
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Create database object globally
db = SQLAlchemy()

def create_app():
    app = Flask(__name__)

    app.config['SECRET_KEY'] = '9OLWxNDyYHjL9V'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    # Import models before create_all so SQLAlchemy knows which tables to create.
    from app.models import Task  # noqa: F401

    from app.routes.auth import auth_bp
    from app.routes.tasks import task_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(task_bp)

    @app.context_processor
    def inject_now():
        return {'now': datetime.now()}

    with app.app_context():
        db.create_all()

    return app
