from functools import wraps
from flask import request, jsonify
from services.auth_service import generate_token


def auth_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get("Authorization")

        if not auth_header:
            return jsonify({"error": "Token ausente"}), 401

        try:
            token = auth_header.split(" ")[1]
            decoded = generate_token(token)

            request.user = decoded

        except Exception:
            return jsonify({"error": "Token inválido"}), 401

        return f(*args, **kwargs)

    return decorated
