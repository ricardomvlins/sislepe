# utils/generate_hash.py

from services.auth_service import hash_password

print(hash_password("203040"))
