import requests
from app.models.expectativas_transacoesMuniciopio import TransacaoMunicioPix

class ChavePixServico:
    """
    Serviço responsável por coletar os dados da API do BACEN (transações por município)
    e aplicar o pré-processamento definido no processador.
    """

    def __init__(self, url_api, pre_processador):
        self.url_api = url_api
        self.pre_processador = pre_processador

    def obter_e_preprocessar(self):
        resposta = requests.get(self.url_api)
        resposta.raise_for_status()
        dados = resposta.json()
        dados_brutos = dados.get("value", [])
        
        processados = [self.pre_processador.processar(item) for item in dados_brutos]
        return processados
