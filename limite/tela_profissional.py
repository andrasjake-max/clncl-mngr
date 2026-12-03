import FreeSimpleGUI as sg
from limite.tela_abstrata import TelaAbstrata

CABECALHO = ["Nome", "CPF", "Celular", "Especialidade", "Registro"]


class TelaProfissional(TelaAbstrata):
    def init_components(self) -> None:
        self.monta_menu("PROFISSIONAIS DE SAUDE", {
            1: "Incluir Profissional", 2: "Alterar Profissional",
            3: "Listar Profissionais", 4: "Excluir Profissional",
            0: "Retornar"})

    def pega_dados_profissional(
            self, dados_atuais: dict | None = None) -> dict | None:
        atuais = dados_atuais or {"nome": "", "celular": "", "cpf": "",
                                  "especialidade": "",
                                  "registro_profissional": ""}
        campos = [
            self.linha_campo("Nome", sg.InputText(atuais["nome"],
                                                  key="nome")),
            self.linha_campo("Celular com DDD",
                             sg.InputText(atuais["celular"], key="celular")),
            self.linha_campo("CPF", sg.InputText(atuais["cpf"], key="cpf")),
            self.linha_campo("Especialidade",
                             sg.InputText(atuais["especialidade"],
                                          key="especialidade")),
            self.linha_campo("Registro (ex.: CRM 1234/SC)",
                             sg.InputText(atuais["registro_profissional"],
                                          key="registro_profissional"))]
        return self.le_formulario("DADOS PROFISSIONAL", campos,
                                  self.__converte_dados)

    def __converte_dados(self, values: dict) -> dict:
        return {"nome": self.le_texto(values["nome"], "nome"),
                "celular": self.le_digitos(values["celular"], "celular",
                                           (10, 11)),
                "cpf": self.le_cpf(values["cpf"]),
                "especialidade": self.le_texto(values["especialidade"],
                                               "especialidade"),
                "registro_profissional": self.le_texto(
                    values["registro_profissional"],
                    "registro profissional")}

    def __monta_linhas(self, profissionais: list[dict]) -> list[list]:
        return [[p["nome"], p["cpf"], p["celular"], p["especialidade"],
                 p["registro_profissional"]] for p in profissionais]

    def mostra_profissionais(self, profissionais: list[dict]) -> None:
        self.mostra_tabela("PROFISSIONAIS DE SAUDE", CABECALHO,
                           self.__monta_linhas(profissionais))

    def seleciona_profissional(self,
                               profissionais: list[dict]) -> str | None:
        indice = self.seleciona_linha("SELECIONE O PROFISSIONAL", CABECALHO,
                                      self.__monta_linhas(profissionais))
        if indice is None:
            return None
        return profissionais[indice]["cpf"]
