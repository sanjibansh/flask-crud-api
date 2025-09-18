from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app.db.db import db, migrate
from app.models.users import User
from app.models.posts import Post
from app.utils.error_handler import register_error_handlers  # Add this import

# from flask_migrate import Migrate
from .routes.users_routes import user_bp
from .routes.post_routes import post_bp
import os


def create_app():
    app = Flask(__name__)
    app.config.from_object("app.config.config")
    print("DB URI: ", app.config.get("SQLALCHEMY_DATABASE_URI"))
    # app.config["SQLALCHEMY_DATABASE_URI"] = app.config.get(
    #     "SQLALCHEMY_DATABASE_URI",
    #     "postgresql://postgres:Nopassword%4003@localhost/postgres.db",
    # )

    db.init_app(app)
    migrate.init_app(app, db)
    app.register_blueprint(user_bp)
    app.register_blueprint(post_bp)

    register_error_handlers(app)

    # migrate = Migrate(app, db)

    return app
