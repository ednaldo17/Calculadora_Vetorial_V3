
import sqlite3
from pathlib import Path


DB_PATH = Path("instance/banco.db")
DB_PATH.parent.mkdir(exist_ok=True)


# --- Função para conectar ao banco ---
def get_db_connection():
    conn = sqlite3.connect(DB_PATH)  # cria ou conecta
    conn.row_factory = sqlite3.Row      # permite acessar colunas por nome
    return conn

# --- Cria a tabela ---
def criar_tabela():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            email TEXT,
            senha text
        )
    ''')
    conn.commit()
    conn.close()