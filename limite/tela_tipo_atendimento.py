import FreeSimpleGUI as sg
from limite.tela_abstrata import TelaAbstrata

CABECALHO = ["Codigo", "Nome", "Descricao"]


class TelaTipoAtendimento(TelaAbstrata):
    def init_components(self) -> None:
        self.monta_menu("TIPOS DE ATENDIMENTO", {
            1: "Incluir Tipo", 2: "Alterar Tipo", 3: "Listar Tipos",
            4: "Excluir Tipo", 0: "Retornar"})

    def pega_dados_tipo(self,
                        dados_atuais: dict | None = None) -> dict | None:
        atuais = dados_atuais or {"nome": "", "descricao": ""}
        campos = [
            self.linha_campo("Nome (ex.: Consulta, Exame)",
                             sg.InputText(atuais["nome"], key="nome")),
            self.linha_campo("Descricao", sg.InputText(atuais["descricao"],
                                                       key="descricao"))]
        return self.le_formulario("DADOS TIPO DE ATENDIMENTO", campos,
                                  self.__converte_dados)

    def __converte_dados(self, values: dict) -> dict:
        return {"nome": self.le_texto(values["nome"], "nome"),
                "descricao": self.le_texto(values["descricao"], "descricao",
                                           obrigatorio=False)}

    def __monta_linhas(self, tipos: list[dict]) -> list[list]:
        return [[t["codigo"], t["nome"], t["descricao"]] for t in tipos]

    def mostra_tipos(self, tipos: list[dict]) -> None:
        self.mostra_tabela("TIPOS DE ATENDIMENTO", CABECALHO,
                           self.__monta_linhas(tipos))

    def seleciona_tipo(self, tipos: list[dict]) -> int | None:
        indice = self.seleciona_linha("SELECIONE O TIPO DE ATENDIMENTO",
                                      CABECALHO, self.__monta_linhas(tipos))
        if indice is None:
            return None
        return tipos[indice]["codigo"]
