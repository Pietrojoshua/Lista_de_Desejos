import sqlite3

DB_PATH = './data/desejos.sqlite3'

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS desejos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo_desejo TEXT NOT NULL,
            data_conclusao TEXT,
            imagem TEXT
        );
    """)

    conn.commit()
    conn.close()