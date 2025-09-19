import sqlite3
import hashlib

def hash_password(password):
    # Secure hashing with SHA-256
    return hashlib.sha256(password.encode()).hexdigest()

def login(username, password):
    try:
        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        # ✅ Safe: Use parameterized queries
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", 
                       (username, hash_password(password)))
        result = cursor.fetchone()

        if result:
            print("Login successful ✅")
        else:
            print("Login failed ❌")
    except Exception as e:
        print("Error occurred:", e)
    finally:
        conn.close()

# Example usage
u = input("Enter username: ")
p = input("Enter password: ")
login(u, p)