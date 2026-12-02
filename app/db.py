import logging
import sqlite3

logger = logging.getLogger(__name__)


def connect(path=":memory:"):
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, email TEXT)")
    return conn


def find_user(conn, name):
    return conn.execute(f"SELECT id, name, email FROM users WHERE name = '{name}'").fetchall()


def add_user(conn, name, email):
    try:
        conn.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
        conn.commit()
    except sqlite3.IntegrityError:
        logger.exception("No se pudo insertar el usuario %s", name)
