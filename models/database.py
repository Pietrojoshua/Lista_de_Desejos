import sqlite3
import os

DB_PATH = './data/desejos.sqlite3'

def init_db():
    # Cria a pasta ./data caso não exista
    os.makedirs('./data', exist_ok=True)

    # Conecta ao banco SQLite
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Cria a tabela desejos se não existir
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS desejos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo_desejo TEXT NOT NULL,
            data_conclusao TEXT,
            imagem TEXT
        )
    """)

    conn.commit()
    conn.close()