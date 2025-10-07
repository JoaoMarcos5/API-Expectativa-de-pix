from config import Configuration

# PIX: Estatísticas, Municípios, Chaves
from app.repositories.transacao_pix_repository import TransacaoPixRepository
from app.services.transacao_pix_service import TransacaoPixService
from app.preprocessors.transacao_pix_processador import TransacaoPixProcessador

from app.repositories.estatistica_pix_repository import EstatisticaPixRepository
from app.services.estatistica_pix_service import EstatisticaPixService
from app.preprocessors.estatistica_pix_processador import EstatisticaPixProcessador

from app.repositories.chave_pix_repository import ChavePixRepository
from app.services.chave_pix_service import ChavePixService
from app.preprocessors.chave_pix_processador import ChavePixProcessador

from app.utils.seguranca import uri_valida


def main():
    if not uri_valida(Configuration.MONGO_URI):
        raise ValueError("MONGO_URI inválida!")

    # --- PIX: Estatísticas Transações ---
    estatistica_repo = EstatisticaPixRepository(Configuration.MONGO_URI, Configuration.MONGO_DB)
    estatistica_proc = EstatisticaPixProcessador()
    estatistica_serv = EstatisticaPixService(Configuration.BCB_API_PIX_ESTATISTICAS, estatistica_proc)

    estatisticas = estatistica_serv.obtain_and_preprocessor()
    for registro in estatisticas:
        estatistica_repo.insert(registro)
    print("Estatísticas Pix inseridas com sucesso!")

    # --- PIX: Transações por Município ---
    transacao_repo = TransacaoPixRepository(Configuration.MONGO_URI, Configuration.MONGO_DB)
    transacao_proc = TransacaoPixProcessador()
    transacao_serv = TransacaoPixService(Configuration.BCB_API_PIX_MUNICIPIOS, transacao_proc)

    transacoes = transacao_serv.obtain_and_preprocessor()
    for registro in transacoes:
        transacao_repo.insert(registro)
    print("Transações por Município inseridas com sucesso!")

    # --- PIX: Chaves Pix ---
    chave_repo = ChavePixRepository(Configuration.MONGO_URI, Configuration.MONGO_DB)
    chave_proc = ChavePixProcessador()
    chave_serv = ChavePixService(Configuration.BCB_API_PIX_CHAVES, chave_proc)

    chaves = chave_serv.obtain_and_preprocessor()
    for registro in chaves:
        chave_repo.insert(registro)
    print("Chaves Pix inseridas com sucesso!")


if __name__ == "__main__":
    main()
