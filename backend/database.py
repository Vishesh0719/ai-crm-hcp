import sqlite3

# Connect to SQLite database (will create if not exists)
conn = sqlite3.connect("database.db", check_same_thread=False)
cursor = conn.cursor()

# Create users table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")
conn.commit()

# Add a test user (ignore if already exists)
try:
    cursor.execute("INSERT INTO users (email, password) VALUES (?, ?)", ("test@example.com", "1234"))
    conn.commit()
except:
    pass

def get_user(email):
    cursor.execute("SELECT * FROM users WHERE email=?", (email,))
    return cursor.fetchone()
