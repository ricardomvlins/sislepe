from flask import Blueprint, request, jsonify
from services.auth_service import check_password, generate_token, auth_required
from services.supabase_client import select

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "Username e senha são obrigatórios"}), 400

    # busca usuário no banco
    res = select("users", {"username": f"eq.{username}"})

    print("RES:", res)

    if not res or not isinstance(res, list) or len(res) == 0:
        return jsonify({"error": "Usuário não encontrado"}), 404    

    user = res[0]

    # valida senha
    if not check_password(password, user["password"]):
        return jsonify({"error": "Senha inválida"}), 401

    # gera token
    token = generate_token(user)

    return jsonify({
        "token": token,
        "user": {
            "username": user["username"],
            "nome_completo": user["nome_completo"],
            "gabinete": user["gabinete"],
            "role": user["role"]
        }
    })

@auth_bp.route("/me", methods=["GET"])
@auth_required
def me():
    user_id = request.user["id"]

    # busca no banco o usuário completo
    res = select("users", {"id": f"eq.{user_id}"})

    if not res or len(res) == 0:
        return {"error": "Usuário não encontrado"}, 404

    user = res[0]

    return {
        "user": {
            "id": user["id"],
            "username": user["username"],
            "nome_completo": user["nome_completo"],
            "gabinete": user["gabinete"],
            "role": user["role"]
        }
    }
