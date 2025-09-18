from flask import jsonify
from pydantic import ValidationError as PydanticValidationError
from sqlalchemy.exc import IntegrityError


def register_error_handlers(app):
    @app.errorhandler(PydanticValidationError)
    def handle_pydantic_error(err):
        return jsonify({"error": "Validation Error", "details": err.errors()}), 400

    @app.errorhandler(IntegrityError)
    def handle_integrity_error(err):
        return (
            jsonify({"error": "Database Integrity Error", "details": str(err.orig)}),
            400,
        )

    @app.errorhandler(404)
    def handle_not_found(err):
        return jsonify({"error": "Resource Not Found"}), 404

    @app.errorhandler(500)
    def handle_internal_error(err):
        return jsonify({"error": "Internal Server Error"}), 500
