import sqlite3

def login(username, password):
    conn = sqlite3.connect("usuarios.db")

    try:
        cursor = conn.cursor()

        query = """
            SELECT id, username, password_hash
            FROM usuarios
            WHERE username = ?
        """

        cursor.execute(query, (username,))
        user = cursor.fetchone()

        if user is None:
            return False

        return verificar_senha(password, user[2])

    finally:
        conn.close()