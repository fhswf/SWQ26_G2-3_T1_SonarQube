import crypt
from hashlib import pbkdf2_hmac
import secrets

salt = secrets.token_bytes(16)
hash = hashlib.scrypt(password, salt=salt, n=2**17, r=8, p=1)
