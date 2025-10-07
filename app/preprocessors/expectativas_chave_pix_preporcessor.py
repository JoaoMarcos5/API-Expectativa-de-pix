from app.models.expectativas_pix import ChavePix



class ChavePixProcessador:
    def processar(self, data):
      
        data_str = data.get("Data")
        ispb = data.get("ISPB")
        nome = data.get("Nome")
        natureza_usuario = data.get("NaturezaUsuario")
        tipo_chave = data.get("TipoChave")
        qtd_chaves = int(data.get("qtdChaves", 0))
        
        return ChavePix(
            data_str, ispb, nome, natureza_usuario, tipo_chave, qtd_chaves
        )
