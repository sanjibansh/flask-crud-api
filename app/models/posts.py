from app.db import db
from app.db.db import db
from datetime import datetime


class Post(db.Model):
    __tablename__ = "posts"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=db.func.current_timestamp()
    )
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
