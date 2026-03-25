from flask import Blueprint, jsonify
from middleware.auth_guard import auth_required
from services.supabase_client import select

users_bp = Blueprint("users", __name__)

@users_bp.route("/", methods=["GET"])
@auth_required
def get_users():
    users = select("users")
    return jsonify(users)
