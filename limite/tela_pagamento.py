from limite.tela_abstrata import TelaAbstrata

MODALIDADES = {1: "dinheiro", 2: "pix", 3: "cartao"}
MODALIDADES_TELA = {
    "Dinheiro": "dinheiro",
    "PIX": "pix",
    "Cartão de crédito": "cartao",
}


class TelaPagamento(TelaAbstrata):
    @staticmethod
    def _converte_modalidade(valor: str) -> str:
        try:
            return MODALIDADES_TELA[valor]
        except KeyError as erro:
            raise ValueError("Selecione uma modalidade válida.") from erro

    def tela_opcoes(self) -> int:
        return self.menu("Pagamentos", [
            (1, "Registrar pagamento"),
            (2, "Alterar pagamento"),
            (3, "Listar pagamentos"),
            (4, "Excluir pagamento"),
            (0, "Retornar"),
        ])

    def pega_dados_pagamento(self, bandeiras: tuple) -> dict:
        dados_pagamento = self.formulario(
            "Dados do pagamento",
            [("codigo_atendimento", "Código do atendimento", True),
             ("data", "Data do pagamento (dd/mm/aaaa)", True),
             ("valor_pago", "Valor pago (R$)", True),
             ("modalidade", "Modalidade", True)],
            {"codigo_atendimento": self.converte_inteiro,
             "data": self.converte_data,
             "valor_pago": lambda valor: self.converte_valor(valor, 0.01),
             "modalidade": self._converte_modalidade},
            {"modalidade": list(MODALIDADES_TELA)})
        modalidade = dados_pagamento["modalidade"]
        if modalidade == "pix":
            dados_pagamento.update(self.formulario(
                "Dados do PIX",
                [("cpf_pagador", "CPF do pagador", True)],
                {"cpf_pagador": lambda valor: self.converte_digitos(
                    valor, (11,))}))
        elif modalidade == "cartao":
            dados_pagamento.update(self.formulario(
                "Dados do cartão",
                [("numero_cartao", "Número do cartão", True),
                 ("bandeira", "Bandeira", True)],
                {"numero_cartao": lambda valor: self.converte_digitos(
                    valor, tuple(range(13, 20)))},
                {"bandeira": list(bandeiras)}))
        return dados_pagamento

    def mostra_pagamento(self, dados_pagamento: dict) -> None:
        self.mostra_pagamentos([dados_pagamento])

    def mostra_pagamentos(self, pagamentos: list[dict],
                          continuar_operacao: bool = False) -> bool:
        return self.mostra_lista("Pagamentos", [
            "PAGAMENTO {codigo}\n"
            "Data: {data}\n"
            "Atendimento: {atendimento}\n"
            "Paciente: {paciente}\n"
            "Valor pago: {valor}\n"
            "Modalidade: {modalidade}\n"
            "Detalhes: {detalhes}\n"
            "Restante do atendimento: {restante}".format(
                codigo=dados_pagamento["codigo"],
                data=self.formata_data(dados_pagamento["data"]),
                atendimento=dados_pagamento["atendimento"],
                paciente=dados_pagamento["paciente"],
                valor=self.formata_valor(dados_pagamento["valor_pago"]),
                modalidade=dados_pagamento["modalidade"],
                detalhes=dados_pagamento["detalhes"],
                restante=self.formata_valor(
                    dados_pagamento["valor_restante"]))
            for dados_pagamento in pagamentos], continuar_operacao)

    def seleciona_pagamento(self) -> int:
        return self.le_num_inteiro(
            "Código do pagamento que deseja selecionar: ")
