from database.dragon_dao import DAO

class Service:
    def __init__(self, dao):
        self.dao = dao
        
    def create(self, dragon):
        self.dao.create(dragon.lore, dragon.idade, dragon.voa, dragon.tipo)
        
    def list(self):
        self.dao.list()
    
    def delete(self, id):
        self.dao.delete(id)
    
    def delete_by_type(self, tipo: str):
        self.dao.delete_by_type(tipo)
    
    def delete_by_flyer(self, voa: bool):
        self.dao.delete_by_flyer(voa)
    
    def delete_by_age(self, idade: int, escolha: str):
        self.dao.delete_by_age(idade, escolha)
    
    def contar(self, escolha: str, valor, idads: str):
        self.dao.contar(escolha, valor, idads)
