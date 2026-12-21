import sqlite3


def criar_banco_teste():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    cursor.execute("INSERT INTO usuarios (username, password) VALUES ('admin', 'senha_super_secreta')")
    conn.commit()
    return conn


def login(conn, username: str, password: str) -> bool:
    cursor = conn.cursor()
    # Consulta parametrizada (mitiga SQL Injection)
    query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"
    cursor.execute(query, (username, password))
    return cursor.fetchone() is not None


if __name__ == "__main__":
    conexao = criar_banco_teste()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    if login(conexao, usuario, senha):
        print("Login realizado com sucesso!")
    else:
        print("Credenciais inválidas.")
