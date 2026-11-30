import sqlite3

class DAO:
    def __init__(self, connection):
        self.connection = connection
        self.cursor =  connection.cursor()
        
    def create(self, lore: str, idade: int, voa: bool, tipo: str):
        try:
            self.cursor.execute("INSERT INTO dragons (lore, idade, voa, tipo) VALUES (?, ?, ?, ?)", (lore, idade, voa, tipo))
            self.connection.commit()
            print("Inserção realizada com sucesso.")
            
        except sqlite3.Error as erro:
            print("Erro ao realizar operação.")
    
    
    def list(self):
        try:
            self.cursor.execute("SELECT * FROM dragons")
            self.connection.commit()
            resultados = self.cursor.fetchall()
            for resultado in resultados:
                print(resultado)
            
            print("Leitura realizada com sucesso.")
            
        except sqlite3.Error as erro:
            print("Erro ao ler tabela.")
    
    def delete(self, id: int):
        try:
            self.cursor.execute("DELETE FROM dragons WHERE id = ?", (id,))
            self.connection.commit()
            print("Exclusão de registro realizada com sucesso.")
            
        except sqlite3.Error as erro:
            print("O ID informado não corresponde a nenhum registro.")
            
    def delete_by_type(self, tipo: str):
        try:
            self.cursor.execute("DELETE FROM dragons WHERE tipo = ?", (tipo,))
        
        except:
            print("Erro ao executar query.")
    
    def delete_by_flyer(self, voa: bool):
        try:
            self.cursor.execute("DELETE FROM dragons WHERE voa = ?", (voa,))
        
        except:
            print("Erro ao executar query.")
    
    def delete_by_age(self, idade: int, escolha: str):
        try:
            if escolha == "igual":
                self.cursor.execute("DELETE FROM dragons WHERE idade = ?", (idade,))
                
            elif escolha == "maior que":
                self.cursor.execute("DELETE FROM dragons WHERE idade > ?", (idade,))
                
            elif escolha == "menor que":
                self.cursor.execute("DELETE FROM dragons WHERE idade < ?", (idade,))
                
        except:
            print("Erro ao executar query.")
    
    def contar(self, escolha: str, valor, idads: str):
        try:
            if escolha == "tipo":
                self.cursor.execute("SELECT COUNT(*) FROM dragons WHERE tipo = ?", (valor,))
                result = self.cursor.fetchone()
                print(result, " dragões serão afetados.")
                
            elif escolha == "voa":
                self.cursor.execute("SELECT COUNT(*) FROM dragons WHERE voa = ?", (valor,))
                result = self.cursor.fetchone()
                print(result, " dragões serão afetados.")
                
            else:
                if idads == "maior que":
                    self.cursor.execute("SELECT COUNT(*) FROM dragons WHERE idade > ?", (valor,))
                    result = self.cursor.fetchone()
                    print(result, " dragões serão afetados.")
                
                elif idads == "menor que":
                    self.cursor.execute("SELECT COUNT(*) FROM dragons WHERE idade < ?", (valor,))
                    result = self.cursor.fetchone()
                    print(result, " dragões serão afetados.")
                    
                else:
                    self.cursor.execute("SELECT COUNT(*) FROM dragons WHERE tipo = ?", (valor,))
                    result = self.cursor.fetchone()
                    print(result, " dragões serão afetados.")
            
        except:
            print("Erro ao executar query.")