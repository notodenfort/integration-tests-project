import sqlite3

def init_db(connection):
    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)
    connection.commit()

def add_user(connection, name):
    connection.execute("INSERT INTO users (name) VALUES (?)", (name,))
    connection.commit()

def get_user_by_name(connection, name):
    cursor = connection.execute("SELECT id, name FROM users WHERE name = ?", (name,))
    return cursor.fetchone()

def get_all_users(connection):
    cursor = connection.execute("SELECT id, name FROM users")
    return cursor.fetchall()