from app.models.expectativas_transacoesMuniciopio import TransacaoMunicioPix


class TransacaoPixProcessador:
    def processar(self, data):
      
        data_str = data.get("DataBase")
        municipio = data.get("Municipio")
        uf = data.get("UF")
        quantidade = int(data.get("QuantidadeTransacoes", 0))
        valor = float(data.get("ValorTotalTransacoes", 0.0))

        return TransacaoMunicioPix(
            data_str, municipio, uf, quantidade, valor
        )