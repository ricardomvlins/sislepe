from flask import Blueprint, request, jsonify
from middleware.auth_guard import auth_required
from services.auth_service import hash_password
from services.supabase_client import insert

admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/create-user", methods=["POST"])
@auth_required
def create_user():
    user = request.user

    if user.get("role") != "admin":
        return jsonify({"error": "Acesso negado"}), 403

    data = request.json

    username = data.get("username")
    password = data.get("password")
    nome_completo = data.get("nome_completo")
    gabinete = data.get("gabinete")

    if not all([username, password, nome_completo, gabinete]):
        return jsonify({"error": "Campos obrigatórios faltando"}), 400

    hashed = hash_password(password)

    result = insert("users", {
        "username": username,
        "password": hashed,
        "nome_completo": nome_completo,
        "gabinete": gabinete,
        "role": "user"
    })

    return jsonify(result)
