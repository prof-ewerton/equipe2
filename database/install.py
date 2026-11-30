import sqlite3
from database.connection import get_db_connection

def instalar():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        print("Conexão à base de dados realizada com sucesso.")
        
    except sqlite3.Error as erro:
        print("Erro ao conectar com o banco.")
        
    try:
        cursor.execute("DROP TABLE IF EXISTS dragons")
        
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS dragons(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tipo TEXT,
        lore TEXT,
        idade INTEGER NOT NULL DEFAULT 0,
        voa BOOLEAN)
        """)
        
        connection.commit()
        
    except sqlite3.Error as erro:
        print("Erro ao criar tabela.")
        
    finally:
        connection.close()
        print("Conexão encerrada.")
        
    

instalar()

def install():

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("DROP TABLE IF EXISTS cavaleiros")

        cursor.execute("""
            CREATE TABLE cavaleiros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                nivel INTEGER NOT NULL,
                possuiDragao BOOLEAN NOT NULL,
                classe TEXT NOT NULL
            )
        """)

        cavaleiros = [
            ("Arthur", 10, True, "Guerreiro"),
            ("Merlin", 20, False, "Mago"),
            ("Lancelot", 15, True, "Paladino"),
            ("Galahad", 8, False, "Paladino"),
            ("Percival", 12, True, "Guerreiro")
        ]

        cursor.executemany("""
            INSERT INTO cavaleiros
            (nome, nivel, possuiDragao, classe)
            VALUES (?, ?, ?, ?)
        """, cavaleiros)

        connection.commit()

        print("Banco instalado com sucesso!")
        
        cursor.execute("""
            UPDATE cavaleiro set (nome = ?, nivel = ?, possuidragao = ?, classe = ?), where id = ?
        """)
        
    finally:
        connection.close()


if __name__ == "__main__":
    install()
    