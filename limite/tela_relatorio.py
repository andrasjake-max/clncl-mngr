from limite.tela_abstrata import TelaAbstrata


class TelaRelatorio(TelaAbstrata):
    def init_components(self) -> None:
        self.monta_menu("RELATORIOS", {
            1: "Clinicas com maior numero de atendimentos",
            2: "Atendimentos mais caros e mais baratos",
            3: "Procedimentos mais realizados",
            4: "Procedimentos mais caros e mais baratos", 0: "Retornar"})

    def mostra_clinicas(self, clinicas: list[dict]) -> None:
        linhas = [["{}o".format(posicao), c["nome"], c["cidade"],
                   c["quantidade"]]
                  for posicao, c in enumerate(clinicas, start=1)]
        self.mostra_tabela("CLINICAS COM MAIOR NUMERO DE ATENDIMENTOS",
                           ["Posicao", "Clinica", "Cidade", "Atendimentos"],
                           linhas)

    def mostra_atendimentos(self, atendimentos: list[dict]) -> None:
        linhas = [[a["rotulo"], a["codigo"], a["tipo"], a["paciente"],
                   a["profissional"], self.formata_data(a["data"]),
                   self.formata_valor(a["valor_total"])]
                  for a in atendimentos]
        self.mostra_tabela("ATENDIMENTOS MAIS CAROS E MAIS BARATOS",
                           ["Classificacao", "Atendimento", "Tipo",
                            "Paciente", "Profissional", "Data", "Total"],
                           linhas)

    def mostra_procedimentos_realizados(self,
                                        procedimentos: list[dict]) -> None:
        linhas = [["{}o".format(posicao), p["descricao"], p["quantidade"]]
                  for posicao, p in enumerate(procedimentos, start=1)]
        self.mostra_tabela("PROCEDIMENTOS MAIS REALIZADOS",
                           ["Posicao", "Procedimento", "Vezes realizado"],
                           linhas)

    def mostra_procedimentos(self, procedimentos: list[dict]) -> None:
        linhas = [[p["rotulo"], p["descricao"], p["codigo_atendimento"],
                   self.formata_valor(p["custo"]), p["profissional"]]
                  for p in procedimentos]
        self.mostra_tabela("PROCEDIMENTOS MAIS CAROS E MAIS BARATOS",
                           ["Classificacao", "Procedimento", "Atendimento",
                            "Custo", "Profissional"], linhas)
