from app.db.db import db
from datetime import datetime
import enum


class UserRole(enum.Enum):
    ADMIN = "ADMIN"
    USER = "USER"


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False, unique=True)
    email = db.Column(db.String(100), nullable=False, unique=True)
    role = db.Column(db.Enum(UserRole), default=UserRole.USER, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(
        # db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
        db.DateTime,
        default=db.func.current_timestamp(),
        onupdate=db.func.current_timestamp(),
    )
    is_active = db.Column(db.Boolean, default=True, nullable=False)

    posts = db.relationship("Post", backref="user", cascade="all, delete-orphan")
