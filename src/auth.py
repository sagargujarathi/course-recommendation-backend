import os
import sqlite3
import hashlib
import jwt
import datetime
from typing import Tuple

# Database and JWT configuration
DB_PATH = 'users.db'
# Read JWT secret from environment for security in production. Falls back to a dev placeholder.
JWT_SECRET = os.environ.get('JWT_SECRET', 'replace_this_with_a_strong_secret')
JWT_ALGORITHM = 'HS256'


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL
    )''')
    return conn


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def signup(username: str, password: str) -> Tuple[bool, str]:
    conn = get_db_connection()
    try:
        conn.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)',
                     (username, hash_password(password)))
        conn.commit()
        return True, 'Signup successful.'
    except sqlite3.IntegrityError:
        return False, 'Username already exists.'
    finally:
        conn.close()


def _generate_token(username: str, expires_minutes: int = 60) -> str:
    payload = {
        'sub': username,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(minutes=expires_minutes),
        'iat': datetime.datetime.utcnow()
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)


def verify_token(token: str) -> Tuple[bool, str]:
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return True, payload.get('sub')
    except Exception as e:
        return False, str(e)


def login(username: str, password: str) -> Tuple[bool, str]:
    conn = get_db_connection()
    cursor = conn.execute('SELECT password_hash FROM users WHERE username = ?', (username,))
    row = cursor.fetchone()
    conn.close()
    if row and row[0] == hash_password(password):
        token = _generate_token(username)
        return True, token
    else:
        return False, 'Invalid username or password.'
