import sqlite3

DB = "training.db"

def setup_database():
    conn = sqlite3.connect(DB)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT
        )
    """)
    conn.execute(
        "INSERT OR IGNORE INTO users VALUES (1, 'student', 'demo123')"
    )
    conn.commit()
    conn.close()

def vulnerable_login(username, password):
    conn = sqlite3.connect(DB)

    query = (
        "SELECT * FROM users WHERE username = '"
        + username
        + "' AND password = '"
        + password
        + "'"
    )

    try:
        result = conn.execute(query).fetchone()
    except sqlite3.Error as error:
        print("Database error:", error)
        result = None

    conn.close()
    return result

def secure_login(username, password):
    conn = sqlite3.connect(DB)

    result = conn.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, password)
    ).fetchone()

    conn.close()
    return result

if __name__ == "__main__":
    setup_database()

    username = input("Username: ")
    password = input("Password: ")

    print("\nVulnerable login:", "SUCCESS" if vulnerable_login(username, password) else "FAILED")
    print("Secure login:", "SUCCESS" if secure_login(username, password) else "FAILED")
