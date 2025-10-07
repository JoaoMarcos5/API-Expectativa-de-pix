from pymongo import MongoClient

class ChavePixRepositorio:
    def __init__(self, mongo_uri, mongo_db):
        self.cliente = MongoClient(mongo_uri)
        self.colecao = self.cliente[mongo_db]["chaves_pix"]

    def inserir(self, chave_pix):
        # Insere um documento ChavePix na coleção
        self.colecao.insert_one(chave_pix.to_dict())