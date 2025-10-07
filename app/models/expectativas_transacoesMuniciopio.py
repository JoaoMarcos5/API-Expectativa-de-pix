class TransacaoMunicioPix:
    def __init__(self, data, municipio, uf, quantidade, valor):
        self.data = data
        self.municipio = municipio
        self.uf = uf
        self.quantidade = quantidade
        self.valor = valor

    def to_dict(self):
        return {
            "data": self.data,
            "municipio": self.municipio,
            "uf": self.uf,
            "quantidade": self.quantidade,
            "valor": self.valor
        }