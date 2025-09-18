from functools import wraps

from flask import request
from pydantic import ValidationError


def validate_request(schema):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            try:
                data = request.get_json()
                validated_data = schema(**data)  # Pydantic validation
            except ValidationError as err:
                return {"errors": err.errors()}, 400
            return f(*args, **kwargs)

        return wrapper

    return decorator


# from functools import wraps
# from flask import request, jsonify
# from pydantic import ValidationError


# def validate_request(schema_class):
#     def decorator(f):
#         @wraps(f)
#         def wrapper(*args, **kwargs):
#             try:
#                 data = request.get_json()
#                 validated = schema_class(**data)  # Pydantic validation
#             except ValidationError as err:
#                 return (
#                     jsonify({"error": "Validation failed", "details": err.errors()}),
#                     422,
#                 )
#             return f(validated, *args, **kwargs)

#         return wrapper

#     return decorator
