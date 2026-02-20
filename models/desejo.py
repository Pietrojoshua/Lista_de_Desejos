import sqlite3

DB_PATH = './data/desejos.sqlite3'

class Desejo:
    def __init__(self, titulo=None, data=None,imagem = None, id=None):
        self.id = id
        self.titulo = titulo
        self.data = data
        self.imagem = imagem

    def salvar(self):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO desejos (titulo_desejo, data_conclusao) VALUES (?, ?, ?)",
            (self.titulo, self.data, self.imagem)
        )
        conn.commit()
        conn.close()

    @classmethod
    def obter_desejos(cls):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT id, titulo_desejo, data_conclusao, imagem FROM desejos")
        resultados = cursor.fetchall()
        conn.close()
        return resultados

    @classmethod
    def id(cls, id):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT titulo_desejo, data_conclusao, imagem FROM desejos WHERE id = ?",
            (id,)
        )
        titulo, data = cursor.fetchone()
        conn.close()
        return cls(titulo, data, id)

    def excluir(self):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM desejos WHERE id = ?", (self.id,))
        conn.commit()
        conn.close()

    def atualizar(self):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE desejos SET titulo_desejo = ?, data_conclusao = ?, imagem = ?, WHERE id = ?",
            (self.titulo, self.data, self.id)
        )
        conn.commit()
        conn.close()