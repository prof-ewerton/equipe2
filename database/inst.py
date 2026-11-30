from database.connection import get_connection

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
    
    
    