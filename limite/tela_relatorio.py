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
        self.mostra_itens([texto])

    def mostra_itens(self, itens: list[str]) -> None:
        self.mostra_lista(self.__titulo, itens)

    def mostra_clinica(self, posicao: int, dados_clinica: dict) -> None:
        self.mostra_clinicas([(posicao, dados_clinica)])

    def mostra_clinicas(self, clinicas: list[tuple[int, dict]]) -> None:
        self.mostra_itens([
            "{}º - {} ({}): {} atendimento(s)".format(
                posicao, dados["nome"], dados["cidade"],
                dados["quantidade"])
            for posicao, dados in clinicas])

    def mostra_atendimento(self, rotulo: str,
                           dados_atendimento: dict) -> None:
        self.mostra_atendimentos([(rotulo, dados_atendimento)])

    def mostra_atendimentos(
            self, atendimentos: list[tuple[str, dict]]) -> None:
        self.mostra_itens([
            "{}: atendimento {} - {} - {} com {} em {} - total {}".format(
                rotulo, dados["codigo"], dados["tipo"], dados["paciente"],
                dados["profissional"], self.formata_data(dados["data"]),
                self.formata_valor(dados["valor_total"]))
            for rotulo, dados in atendimentos])

    def mostra_procedimento_realizado(
            self, posicao: int, dados_procedimento: dict) -> None:
        self.mostra_procedimentos_realizados([(posicao, dados_procedimento)])

    def mostra_procedimentos_realizados(
            self, procedimentos: list[tuple[int, dict]]) -> None:
        self.mostra_itens([
            "{}º - {}: realizado {} vez(es)".format(
                posicao, dados["descricao"], dados["quantidade"])
            for posicao, dados in procedimentos])

    def mostra_procedimento(self, rotulo: str,
                            dados_procedimento: dict) -> None:
        self.mostra_procedimentos([(rotulo, dados_procedimento)])

    def mostra_procedimentos(
            self, procedimentos: list[tuple[str, dict]]) -> None:
        self.mostra_itens([
            "{}: {} (atendimento {}) - {} - por {}".format(
                rotulo, dados["descricao"], dados["codigo_atendimento"],
                self.formata_valor(dados["custo"]), dados["profissional"])
            for rotulo, dados in procedimentos])
