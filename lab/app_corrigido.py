"""Login CORRIGIDO com consulta parametrizada, apenas para laboratório.

Exemplo didático do desafio DIO Agent. Num sistema real, a senha seria
guardada com hash forte (bcrypt ou Argon2), não em texto puro.
"""
import sqlite3


def login(usuario, senha):
    conn = sqlite3.connect("lab.db")
    cursor = conn.cursor()
    # SEGURO: parâmetros separados do comando SQL
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    resultado = cursor.fetchone() is not None
    conn.close()
    return resultado
