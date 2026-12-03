import FreeSimpleGUI as sg
from limite.tela_abstrata import TelaAbstrata, FONTE_TITULO

CABECALHO = ["Nome", "CPF", "Celular", "Nascimento", "Idade", "Responsavel"]


class TelaPaciente(TelaAbstrata):
    def init_components(self) -> None:
        self.monta_menu("PACIENTES", {
            1: "Incluir Paciente", 2: "Alterar Paciente",
            3: "Listar Pacientes", 4: "Excluir Paciente", 0: "Retornar"})

    def pega_dados_paciente(self,
                            dados_atuais: dict | None = None) -> dict | None:
        atuais = dados_atuais or {"nome": "", "celular": "", "cpf": "",
                                  "data_nascimento": None}
        campos = [
            self.linha_campo("Nome", sg.InputText(atuais["nome"],
                                                  key="nome")),
            self.linha_campo("Celular com DDD",
                             sg.InputText(atuais["celular"], key="celular")),
            self.linha_campo("CPF", sg.InputText(atuais["cpf"], key="cpf")),
            self.linha_data("Data de nascimento", "data_nascimento",
                            atuais["data_nascimento"])]
        return self.le_formulario("DADOS PACIENTE", campos,
                                  self.__converte_dados)

    def __converte_dados(self, values: dict) -> dict:
        return {"nome": self.le_texto(values["nome"], "nome"),
                "celular": self.le_digitos(values["celular"], "celular",
                                           (10, 11)),
                "cpf": self.le_cpf(values["cpf"]),
                "data_nascimento": self.le_data(values["data_nascimento"],
                                                "data de nascimento")}

    def pega_cpf_responsavel(self, responsaveis: list[dict]) -> str | None:
        opcoes = ["{} (CPF {})".format(r["nome"], r["cpf"])
                  for r in responsaveis]
        layout = [[sg.Text("RESPONSAVEL", font=FONTE_TITULO)],
                  [sg.Text("Paciente menor de idade: informe o responsavel.")],
                  [sg.Text("O responsavel precisa estar cadastrado como "
                           "paciente maior de idade.")],
                  self.linha_opcoes("Responsavel", "responsavel", opcoes),
                  [sg.Button("Confirmar"), sg.Button("Sem responsavel")]]
        self.define_janela(layout)
        button, values = self.open()
        self.close()
        if button != "Confirmar" or values["responsavel"] not in opcoes:
            return None
        return responsaveis[opcoes.index(values["responsavel"])]["cpf"]

    def __monta_linhas(self, pacientes: list[dict]) -> list[list]:
        return [[p["nome"], p["cpf"], p["celular"],
                 self.formata_data(p["data_nascimento"]), p["idade"],
                 p["responsavel"]] for p in pacientes]

    def mostra_pacientes(self, pacientes: list[dict]) -> None:
        self.mostra_tabela("PACIENTES", CABECALHO,
                           self.__monta_linhas(pacientes))

    def seleciona_paciente(self, pacientes: list[dict]) -> str | None:
        indice = self.seleciona_linha("SELECIONE O PACIENTE", CABECALHO,
                                      self.__monta_linhas(pacientes))
        if indice is None:
            return None
        return pacientes[indice]["cpf"]
