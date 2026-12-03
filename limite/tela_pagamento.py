import FreeSimpleGUI as sg
from limite.tela_abstrata import TelaAbstrata

CABECALHO = ["Codigo", "Data", "Atendimento", "Paciente", "Valor pago",
             "Modalidade", "Detalhes", "Restante"]
MODALIDADES = {"dinheiro": "Dinheiro", "pix": "PIX",
               "cartao": "Cartao de credito"}


class TelaPagamento(TelaAbstrata):
    def init_components(self) -> None:
        self.monta_menu("PAGAMENTOS", {
            1: "Registrar Pagamento", 2: "Alterar Pagamento",
            3: "Listar Pagamentos", 4: "Excluir Pagamento", 0: "Retornar"})

    def pega_dados_pagamento(
            self, bandeiras: tuple, atendimentos: list[dict],
            dados_atuais: dict | None = None) -> dict | None:
        atuais = {"codigo_atendimento": None, "data": None, "valor_pago": "",
                  "modalidade": "dinheiro", "cpf_pagador": "",
                  "numero_cartao": "", "bandeira": ""}
        atuais.update(dados_atuais or {})
        opcoes = ["{} - {} - {} - restante {}".format(
            a["codigo"], a["tipo"], a["paciente"],
            self.formata_valor(a["valor_restante"])) for a in atendimentos]
        chaves = [a["codigo"] for a in atendimentos]
        atual = ""
        if atuais["codigo_atendimento"] in chaves:
            atual = opcoes[chaves.index(atuais["codigo_atendimento"])]
        campos = [
            self.linha_opcoes("Atendimento", "atendimento", opcoes, atual),
            self.linha_data("Data do pagamento", "data", atuais["data"]),
            self.linha_campo("Valor pago (R$)",
                             sg.InputText(atuais["valor_pago"],
                                          key="valor_pago", size=(12, 1))),
            self.linha_campo("Modalidade", *[
                sg.Radio(texto, "modalidade", key=chave,
                         default=atuais["modalidade"] == chave)
                for chave, texto in MODALIDADES.items()]),
            self.linha_campo("CPF do pagador (PIX)",
                             sg.InputText(atuais["cpf_pagador"],
                                          key="cpf_pagador")),
            self.linha_campo("Numero do cartao",
                             sg.InputText(atuais["numero_cartao"],
                                          key="numero_cartao")),
            self.linha_opcoes("Bandeira do cartao", "bandeira",
                              list(bandeiras), atuais["bandeira"])]

        def converte_dados(values: dict) -> dict:
            dados_pagamento = {
                "codigo_atendimento": self.le_opcao(
                    values["atendimento"], "atendimento", opcoes, chaves),
                "data": self.le_data(values["data"], "data do pagamento"),
                "valor_pago": self.le_valor(values["valor_pago"],
                                            "valor pago", minimo=0.01),
                "modalidade": "dinheiro"}
            if values["pix"]:
                dados_pagamento["modalidade"] = "pix"
                dados_pagamento["cpf_pagador"] = self.le_cpf(
                    values["cpf_pagador"], "CPF do pagador")
            elif values["cartao"]:
                dados_pagamento["modalidade"] = "cartao"
                dados_pagamento["numero_cartao"] = self.le_digitos(
                    values["numero_cartao"], "numero do cartao",
                    tuple(range(13, 20)))
                dados_pagamento["bandeira"] = self.le_opcao(
                    values["bandeira"], "bandeira", list(bandeiras),
                    list(bandeiras))
            return dados_pagamento

        return self.le_formulario("DADOS PAGAMENTO", campos, converte_dados)

    def __monta_linhas(self, pagamentos: list[dict]) -> list[list]:
        return [[p["codigo"], self.formata_data(p["data"]), p["atendimento"],
                 p["paciente"], self.formata_valor(p["valor_pago"]),
                 p["modalidade"], p["detalhes"],
                 self.formata_valor(p["valor_restante"])]
                for p in pagamentos]

    def mostra_pagamentos(self, pagamentos: list[dict]) -> None:
        self.mostra_tabela("PAGAMENTOS", CABECALHO,
                           self.__monta_linhas(pagamentos))

    def seleciona_pagamento(self, pagamentos: list[dict]) -> int | None:
        indice = self.seleciona_linha("SELECIONE O PAGAMENTO", CABECALHO,
                                      self.__monta_linhas(pagamentos))
        if indice is None:
            return None
        return pagamentos[indice]["codigo"]
