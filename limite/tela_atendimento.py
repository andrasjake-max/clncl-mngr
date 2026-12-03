import FreeSimpleGUI as sg
from limite.tela_abstrata import TelaAbstrata

CABECALHO = ["Codigo", "Clinica", "Paciente", "Profissional", "Tipo", "Data",
             "Horario", "Valor", "Proced.", "Total", "Restante"]


class TelaAtendimento(TelaAbstrata):
    def init_components(self) -> None:
        self.monta_menu("ATENDIMENTOS", {
            1: "Agendar Atendimento", 2: "Alterar Atendimento",
            3: "Listar Atendimentos", 4: "Excluir Atendimento",
            0: "Retornar"})

    def __opcao_atual(self, opcoes: list[str], chaves: list,
                      chave_atual: int | str | None) -> str:
        if chave_atual in chaves:
            return opcoes[chaves.index(chave_atual)]
        return ""

    def pega_dados_atendimento(
            self, clinicas: list[dict], pacientes: list[dict],
            profissionais: list[dict], tipos: list[dict],
            dados_atuais: dict | None = None) -> dict | None:
        atuais = dados_atuais or {
            "codigo_clinica": None, "cpf_paciente": None,
            "cpf_profissional": None, "codigo_tipo": None, "data": None,
            "hora_inicio": None, "hora_fim": None, "valor": ""}
        opcoes = {
            "clinica": ["{} - {}".format(c["codigo"], c["nome"])
                        for c in clinicas],
            "paciente": ["{} (CPF {})".format(p["nome"], p["cpf"])
                         for p in pacientes],
            "profissional": ["{} - {} (CPF {})".format(
                p["nome"], p["especialidade"], p["cpf"])
                for p in profissionais],
            "tipo": ["{} - {}".format(t["codigo"], t["nome"])
                     for t in tipos]}
        chaves = {"clinica": [c["codigo"] for c in clinicas],
                  "paciente": [p["cpf"] for p in pacientes],
                  "profissional": [p["cpf"] for p in profissionais],
                  "tipo": [t["codigo"] for t in tipos]}
        campos = [
            self.linha_opcoes("Clinica", "clinica", opcoes["clinica"],
                              self.__opcao_atual(opcoes["clinica"],
                                                 chaves["clinica"],
                                                 atuais["codigo_clinica"])),
            self.linha_opcoes("Paciente", "paciente", opcoes["paciente"],
                              self.__opcao_atual(opcoes["paciente"],
                                                 chaves["paciente"],
                                                 atuais["cpf_paciente"])),
            self.linha_opcoes("Profissional", "profissional",
                              opcoes["profissional"],
                              self.__opcao_atual(opcoes["profissional"],
                                                 chaves["profissional"],
                                                 atuais["cpf_profissional"])),
            self.linha_opcoes("Tipo de atendimento", "tipo", opcoes["tipo"],
                              self.__opcao_atual(opcoes["tipo"],
                                                 chaves["tipo"],
                                                 atuais["codigo_tipo"])),
            self.linha_data("Data", "data", atuais["data"]),
            self.linha_hora("Horario de inicio", "hora_inicio",
                            atuais["hora_inicio"]),
            self.linha_hora("Horario de fim", "hora_fim",
                            atuais["hora_fim"]),
            self.linha_campo("Valor (R$)",
                             sg.InputText(atuais["valor"], key="valor",
                                          size=(12, 1)))]

        def converte_dados(values: dict) -> dict:
            return {
                "codigo_clinica": self.le_opcao(
                    values["clinica"], "clinica", opcoes["clinica"],
                    chaves["clinica"]),
                "cpf_paciente": self.le_opcao(
                    values["paciente"], "paciente", opcoes["paciente"],
                    chaves["paciente"]),
                "cpf_profissional": self.le_opcao(
                    values["profissional"], "profissional",
                    opcoes["profissional"], chaves["profissional"]),
                "codigo_tipo": self.le_opcao(
                    values["tipo"], "tipo de atendimento", opcoes["tipo"],
                    chaves["tipo"]),
                "data": self.le_data(values["data"], "data"),
                "hora_inicio": self.le_hora(values["hora_inicio"],
                                            "horario de inicio"),
                "hora_fim": self.le_hora(values["hora_fim"],
                                         "horario de fim"),
                "valor": self.le_valor(values["valor"], "valor")}

        return self.le_formulario("DADOS ATENDIMENTO", campos,
                                  converte_dados)

    def __monta_linhas(self, atendimentos: list[dict]) -> list[list]:
        return [[a["codigo"], a["clinica"], a["paciente"], a["profissional"],
                 a["tipo"], self.formata_data(a["data"]),
                 "{} - {}".format(self.formata_hora(a["hora_inicio"]),
                                  self.formata_hora(a["hora_fim"])),
                 self.formata_valor(a["valor"]), a["qtd_procedimentos"],
                 self.formata_valor(a["valor_total"]),
                 self.formata_valor(a["valor_restante"])]
                for a in atendimentos]

    def mostra_atendimentos(self, atendimentos: list[dict]) -> None:
        self.mostra_tabela("ATENDIMENTOS", CABECALHO,
                           self.__monta_linhas(atendimentos))

    def seleciona_atendimento(self, atendimentos: list[dict]) -> int | None:
        indice = self.seleciona_linha("SELECIONE O ATENDIMENTO", CABECALHO,
                                      self.__monta_linhas(atendimentos))
        if indice is None:
            return None
        return atendimentos[indice]["codigo"]
