from pymongo import MongoClient

class TransacaomunicioPixRepository:
    
    def __init__(self, mongo_uri, mongo_db):
        self.cliente = MongoClient(mongo_uri)
        self.collection = self.cliente[mongo_db]['transacoes_pix']
        
    def insert(self, transacao_pix):
        self.collection.insert_one(transacao_pix.to_dict())

    def insert_many(self, transacoes_pix):
        documentos = [t.to_dict() for t in transacoes_pix]
        self.collection.insert_many(documentos)
