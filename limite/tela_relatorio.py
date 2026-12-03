from limite.tela_abstrata import TelaAbstrata


class TelaRelatorio(TelaAbstrata):
    def __init__(self) -> None:
        self.__titulo = "Relatório"

    def tela_opcoes(self) -> int:
        return self.menu("Relatórios", [
            (1, "Clínicas com mais atendimentos"),
            (2, "Atendimentos mais caros e mais baratos"),
            (3, "Procedimentos mais realizados"),
            (4, "Procedimentos mais caros e mais baratos"),
            (0, "Retornar"),
        ])

    def mostra_titulo(self, titulo: str) -> None:
        self.__titulo = titulo

    def _mostra_item(self, texto: str) -> None:
        self.mostra_mensagem("{}\n\n{}".format(self.__titulo, texto))

    def mostra_clinica(self, posicao: int, dados_clinica: dict) -> None:
        self._mostra_item("{}º - {} ({}): {} atendimento(s)".format(
            posicao, dados_clinica["nome"], dados_clinica["cidade"],
            dados_clinica["quantidade"]))

    def mostra_atendimento(self, rotulo: str,
                           dados_atendimento: dict) -> None:
        self._mostra_item(
            "{}: atendimento {} - {} - {} com {} em {} - total {}".format(
                rotulo, dados_atendimento["codigo"],
                dados_atendimento["tipo"], dados_atendimento["paciente"],
                dados_atendimento["profissional"],
                self.formata_data(dados_atendimento["data"]),
                self.formata_valor(dados_atendimento["valor_total"])))

    def mostra_procedimento_realizado(
            self, posicao: int, dados_procedimento: dict) -> None:
        self._mostra_item("{}º - {}: realizado {} vez(es)".format(
            posicao, dados_procedimento["descricao"],
            dados_procedimento["quantidade"]))

    def mostra_procedimento(self, rotulo: str,
                            dados_procedimento: dict) -> None:
        self._mostra_item(
            "{}: {} (atendimento {}) - {} - por {}".format(
                rotulo, dados_procedimento["descricao"],
                dados_procedimento["codigo_atendimento"],
                self.formata_valor(dados_procedimento["custo"]),
                dados_procedimento["profissional"]))
