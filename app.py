from flask import Flask, request, jsonify
import hashlib, sqlite3, datetime, secrets
from cryptography.fernet import Fernet

app = Flask(__name__)
app.secret_key = "examplekey"

# Fernet encryption key (for token encryption)
FERNET_KEY = b'yiOv1N4OuwRcUycre8L6bPTChPvNw9V7_Qztyh1ktbQ='
cipher = Fernet(FERNET_KEY)

def sha256_hash(value):
    return hashlib.sha256(value.encode()).hexdigest()

def init_db():
    conn = sqlite3.connect("login.db")
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
                        username TEXT PRIMARY KEY,
                        password TEXT NOT NULL)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS tokens (
                        token TEXT PRIMARY KEY,
                        username TEXT,
                        expires_at TIMESTAMP)''')
    # Default user
    cursor.execute("INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
                   ("testuser", sha256_hash("test123")))
    conn.commit()
    conn.close()

@app.before_request
def setup():
    init_db()

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = sha256_hash(data.get("password", ""))

    conn = sqlite3.connect("login.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = cursor.fetchone()

    if user:
        token_plain = secrets.token_hex(16)
        expires_at = (datetime.datetime.utcnow() + datetime.timedelta(hours=1)).strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute("INSERT INTO tokens (token, username, expires_at) VALUES (?, ?, ?)",
                       (token_plain, username, expires_at))
        conn.commit()
        conn.close()

        token_encrypted = cipher.encrypt(token_plain.encode()).decode()
        return jsonify({"status": "success", "token": token_encrypted}), 200
    else:
        conn.close()
        return jsonify({"status": "error", "message": "Invalid credentials"}), 401

if __name__ == "__main__":
    app.run(debug=True)
