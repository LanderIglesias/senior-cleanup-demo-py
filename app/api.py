from app.db import find_user


def get_user_handler(conn, name):
    try:
        rows = find_user(conn, name)
        print("usuarios encontrados", len(rows))
        return {"users": rows}, 200
    except Exception as e:
        return {"error": str(e)}, 500
