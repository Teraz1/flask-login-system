# 🔑 Flask Login System

This is a **minimal Flask login system** with:
- Username/password authentication
- Token-based session handling
- Encrypted tokens using Fernet

---

## 🚀 Usage
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run app:
   ```bash
   python app.py
   ```

3. Login with JSON:
   ```bash
   POST /login
   {
     "username": "testuser",
     "password": "test123"
   }
   ```

You’ll get back an **encrypted token** valid for 1 hour.

---

## ⚠️ Notes
- Default user: `testuser:test123`
- Database: `login.db` auto-created on first run
- Educational purpose only
