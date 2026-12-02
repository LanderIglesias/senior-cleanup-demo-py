import logging
import sqlite3

from app.db import find_user

logger = logging.getLogger(__name__)


def get_user_handler(conn, name):
    try:
        rows = find_user(conn, name)
        return {"users": rows}, 200
    except sqlite3.Error:
        logger.exception("Error al buscar usuarios")
        return {"error": "Error interno del servidor"}, 500
