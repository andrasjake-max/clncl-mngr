import FreeSimpleGUI as sg
from limite.tela_abstrata import TelaAbstrata

CABECALHO = ["Atendimento", "Procedimento", "Descricao", "Custo",
             "Profissional"]
CABECALHO_ATENDIMENTOS = ["Codigo", "Clinica", "Paciente", "Tipo", "Data",
                          "Total"]


class TelaProcedimento(TelaAbstrata):
    def init_components(self) -> None:
        self.monta_menu("PROCEDIMENTOS REALIZADOS", {
            1: "Registrar Procedimento", 2: "Alterar Procedimento",
            3: "Listar Procedimentos", 4: "Excluir Procedimento",
            0: "Retornar"})

    def pega_dados_procedimento(
            self, profissionais: list[dict],
            dados_atuais: dict | None = None) -> dict | None:
        atuais = dados_atuais or {"descricao": "", "custo": "",
                                  "cpf_profissional": None}
        opcoes = ["{} - {} (CPF {})".format(p["nome"], p["especialidade"],
                                            p["cpf"]) for p in profissionais]
        chaves = [p["cpf"] for p in profissionais]
        atual = ""
        if atuais["cpf_profissional"] in chaves:
            atual = opcoes[chaves.index(atuais["cpf_profissional"])]
        campos = [
            self.linha_campo("Descricao", sg.InputText(atuais["descricao"],
                                                       key="descricao")),
            self.linha_campo("Custo (R$)",
                             sg.InputText(atuais["custo"], key="custo",
                                          size=(12, 1))),
            self.linha_opcoes("Profissional responsavel", "profissional",
                              opcoes, atual)]

        def converte_dados(values: dict) -> dict:
            return {"descricao": self.le_texto(values["descricao"],
                                               "descricao"),
                    "custo": self.le_valor(values["custo"], "custo"),
                    "cpf_profissional": self.le_opcao(
                        values["profissional"], "profissional", opcoes,
                        chaves)}

        return self.le_formulario("DADOS PROCEDIMENTO", campos,
                                  converte_dados)

    def __monta_linhas(self, procedimentos: list[dict]) -> list[list]:
        return [[p["codigo_atendimento"], p["codigo"], p["descricao"],
                 self.formata_valor(p["custo"]), p["profissional"]]
                for p in procedimentos]

    def mostra_procedimentos(self, procedimentos: list[dict]) -> None:
        self.mostra_tabela("PROCEDIMENTOS REALIZADOS", CABECALHO,
                           self.__monta_linhas(procedimentos))

    def seleciona_atendimento(self, atendimentos: list[dict]) -> int | None:
        linhas = [[a["codigo"], a["clinica"], a["paciente"], a["tipo"],
                   self.formata_data(a["data"]),
                   self.formata_valor(a["valor_total"])]
                  for a in atendimentos]
        indice = self.seleciona_linha("SELECIONE O ATENDIMENTO",
                                      CABECALHO_ATENDIMENTOS, linhas)
        if indice is None:
            return None
        return atendimentos[indice]["codigo"]

    def seleciona_procedimento(
            self, procedimentos: list[dict]) -> tuple[int, int] | None:
        indice = self.seleciona_linha("SELECIONE O PROCEDIMENTO", CABECALHO,
                                      self.__monta_linhas(procedimentos))
        if indice is None:
            return None
        return (procedimentos[indice]["codigo_atendimento"],
                procedimentos[indice]["codigo"])
