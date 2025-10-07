from app.models.expectativa_estatisticas import estatisticaPix

class EstatisticaPixProcessador:
    def processar(self, data):
        data_str = data.get("Database")
        modalidade = data.get("ModalidadeTransacao")
        natureza = data.get("NaturezaTransacao")
        quantidade = int(data.get("QuantidadeTransacoes", 0))
        valor = float(data.get("ValorTotalTransacoes", 0.0))

        return estatisticaPix(
            data_str, modalidade, natureza, quantidade, valor
        )
