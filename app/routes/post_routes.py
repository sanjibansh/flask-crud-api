from flask import Blueprint, request
from app.db.db import db
from app.models.posts import Post
from app.schemas.post_schema import PostCreateSchema, PostResponseSchema


post_bp = Blueprint("post", __name__, url_prefix="/posts")


@post_bp.route("/create_post", methods=["POST"])
def create_post():
    post = request.get_json()
    post_schema = PostCreateSchema(**post)

    post = Post(
        title=post_schema.title,
        content=post_schema.content,
        user_id=post_schema.user_id,
    )

    db.session.add(post)
    db.session.commit()

    # return {
    #     "message": "Post created",
    #     "post": PostResponseSchema.from_orm(post).dict(),
    # }, 201

    post_schema = PostResponseSchema.model_validate(post)  # v2 replacement for from_orm

    return {
        "message": "Post created",
        "post": post_schema.model_dump(
            mode="json"
        ),  # ensures json_encoders are applied
    }, 201


@post_bp.route("/get", methods=["GET"])
def get_posts():
    posts = Post.query.all()
    return {
        "message": "List of posts",
        "posts": [PostResponseSchema.from_orm(post).dict() for post in posts],
    }, 200
