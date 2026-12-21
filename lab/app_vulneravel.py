"""Login VULNERÁVEL a SQL Injection, apenas para laboratório.

Exemplo didático do desafio DIO Agent. Não use em produção.
"""
import sqlite3


def login(usuario, senha):
    conn = sqlite3.connect("lab.db")
    cursor = conn.cursor()
    # VULNERÁVEL: entrada do usuário concatenada na consulta
    query = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    cursor.execute(query)
    resultado = cursor.fetchone() is not None
    conn.close()
    return resultado
