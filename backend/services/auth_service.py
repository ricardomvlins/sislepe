import bcrypt
import jwt
from datetime import datetime, timedelta
from config import Config
from functools import wraps
from flask import request, jsonify


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def check_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode(), hashed.encode())


def generate_token(user: dict):
    payload = {
        "id": user["id"],
        "username": user["username"],
        "role": user.get("role", "user"),
        "exp": datetime.utcnow() + timedelta(hours=8)
    }

    return jwt.encode(payload, Config.SECRET_KEY, algorithm="HS256")

def auth_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None

        # pegar header Authorization
        auth_header = request.headers.get("Authorization")

        if auth_header and auth_header.startswith("Bearer "):
            token = auth_header.split(" ")[1]

        if not token:
            return jsonify({"error": "Token não fornecido"}), 401

        try:
            # 👇 usa a MESMA chave que você já usa
            data = jwt.decode(token, Config.SECRET_KEY, algorithms=["HS256"])

            # salva usuário no request
            request.user = data

        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Token expirado"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "Token inválido"}), 401

        return f(*args, **kwargs)

    return decorated
