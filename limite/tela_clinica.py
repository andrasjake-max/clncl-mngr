import FreeSimpleGUI as sg
from limite.tela_abstrata import TelaAbstrata

CABECALHO = ["Codigo", "Nome", "Cidade", "Descricao", "Funcionamento",
             "Profissionais"]
CABECALHO_PROFISSIONAIS = ["Nome", "CPF", "Especialidade"]


class TelaClinica(TelaAbstrata):
    def init_components(self) -> None:
        self.monta_menu("CLINICAS", {
            1: "Incluir Clinica", 2: "Alterar Clinica",
            3: "Listar Clinicas", 4: "Excluir Clinica",
            5: "Vincular Profissional a Clinica",
            6: "Desvincular Profissional da Clinica", 0: "Retornar"})

    def pega_dados_clinica(self,
                           dados_atuais: dict | None = None) -> dict | None:
        atuais = dados_atuais or {"nome": "", "cidade": "", "descricao": "",
                                  "horario_abertura": None,
                                  "horario_fechamento": None}
        campos = [
            self.linha_campo("Nome", sg.InputText(atuais["nome"],
                                                  key="nome")),
            self.linha_campo("Cidade", sg.InputText(atuais["cidade"],
                                                    key="cidade")),
            self.linha_campo("Descricao", sg.InputText(atuais["descricao"],
                                                       key="descricao")),
            self.linha_hora("Horario de abertura", "horario_abertura",
                            atuais["horario_abertura"]),
            self.linha_hora("Horario de fechamento", "horario_fechamento",
                            atuais["horario_fechamento"])]
        return self.le_formulario("DADOS CLINICA", campos,
                                  self.__converte_dados)

    def __converte_dados(self, values: dict) -> dict:
        return {"nome": self.le_texto(values["nome"], "nome"),
                "cidade": self.le_texto(values["cidade"], "cidade"),
                "descricao": self.le_texto(values["descricao"], "descricao",
                                           obrigatorio=False),
                "horario_abertura": self.le_hora(values["horario_abertura"],
                                                 "horario de abertura"),
                "horario_fechamento": self.le_hora(
                    values["horario_fechamento"], "horario de fechamento")}

    def __monta_linhas(self, clinicas: list[dict]) -> list[list]:
        return [[c["codigo"], c["nome"], c["cidade"], c["descricao"],
                 "{} as {}".format(self.formata_hora(c["horario_abertura"]),
                                   self.formata_hora(
                                       c["horario_fechamento"])),
                 ", ".join(c["profissionais"]) or "nenhum"]
                for c in clinicas]

    def mostra_clinicas(self, clinicas: list[dict]) -> None:
        self.mostra_tabela("CLINICAS", CABECALHO,
                           self.__monta_linhas(clinicas))

    def seleciona_clinica(self, clinicas: list[dict]) -> int | None:
        indice = self.seleciona_linha("SELECIONE A CLINICA", CABECALHO,
                                      self.__monta_linhas(clinicas))
        if indice is None:
            return None
        return clinicas[indice]["codigo"]

    def seleciona_profissional(self,
                               profissionais: list[dict]) -> str | None:
        linhas = [[p["nome"], p["cpf"], p["especialidade"]]
                  for p in profissionais]
        indice = self.seleciona_linha("SELECIONE O PROFISSIONAL",
                                      CABECALHO_PROFISSIONAIS, linhas)
        if indice is None:
            return None
        return profissionais[indice]["cpf"]
