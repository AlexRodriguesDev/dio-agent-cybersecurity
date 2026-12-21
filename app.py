import sqlite3

# Exemplo VULNERÁVEL (apenas para laboratório e análise do agente)
def login_vulneravel(usuario, senha):
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{usuario}' AND password = '{senha}'"
    cursor.execute(query)
    return cursor.fetchone()

# Exemplo CORRIGIDO (consulta parametrizada contra SQL Injection)
def login_seguro(usuario, senha):
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (usuario, senha))
    return cursor.fetchone()
