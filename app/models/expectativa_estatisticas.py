class estatisticaPix:
    def __init__(self, data, ispb, nome, natureza_usuario, tipo_chave, qtd_chaves):
        self.data = data
        self.ispb = ispb
        self.nome = nome
        self.natureza_usuario = natureza_usuario
        self.tipo_chave = tipo_chave
        self.qtd_chaves = qtd_chaves

    def to_dict(self):
        return {
            "data": self.data,
            "ispb": self.ispb,
            "nome": self.nome,
            "natureza_usuario": self.natureza_usuario,
            "tipo_chave": self.tipo_chave,
            "qtd_chaves": self.qtd_chaves
        }
