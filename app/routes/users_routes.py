from datetime import datetime
from flask import Blueprint, request
from app import db
from app.models.users import User
from app.schemas.user_schema import UserResponseSchema, UserSchema
from app.utils.decorators import validate_request

user_bp = Blueprint("user", __name__, url_prefix="/users")


@user_bp.route("/create_user", methods=["POST"])
# def create_user():
#     user = request.get_json()
#     user_schema = UserSchema(**user)
#     user_data = User(
#         username=user_schema.username,
#         email=user_schema.email,
#         role=user_schema.role,
#         is_active=user_schema.is_active,
#     )


@validate_request(UserSchema)
def create_user(valid_user: UserSchema):
    user_data = User(
        username=valid_user.username,
        email=valid_user.email,
        role=valid_user.role,
        is_active=valid_user.is_active,
    )

    db.session.add(user_data)
    db.session.commit()
    return {
        "message": "User created",
        "user": UserResponseSchema.from_orm(user_data).dict(),
    }, 201


@user_bp.route("/get_users", methods=["GET"])
def get_users():
    users = User.query.all()
    return {
        "message": "List of users",
        "users": [UserResponseSchema.from_orm(user_data).dict() for user_data in users],
    }, 200
