from api import database as db
from api import hashutils as hu
from api.config import PEPPER, hash_size
username = "admin"
pwd = "admin"

salt = hu.generate_salt(hash_size)
password_hash = hu.create_password_hash(pwd, salt, PEPPER)
db.add_user(username, salt, password_hash)