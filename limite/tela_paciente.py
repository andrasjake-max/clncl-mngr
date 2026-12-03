from datetime import date, datetime

from limite.tela_abstrata import TelaAbstrata


class TelaPaciente(TelaAbstrata):
    @staticmethod
    def _valida_digitos(valor: str, tamanhos: tuple[int, ...]) -> str:
        digitos = "".join(caractere for caractere in valor
                          if caractere.isdigit())
        if len(digitos) not in tamanhos:
            raise ValueError(
                "Informe {} dígitos.".format(
                    " ou ".join(str(tamanho) for tamanho in tamanhos)))
        return digitos

    @staticmethod
    def _converte_data(valor: str) -> date:
        try:
            return datetime.strptime(valor, "%d/%m/%Y").date()
        except ValueError as erro:
            raise ValueError("Use o formato dd/mm/aaaa.") from erro

    def tela_opcoes(self) -> int:
        return self.menu("Pacientes", [
            (1, "Incluir paciente"),
            (2, "Alterar paciente"),
            (3, "Listar pacientes"),
            (4, "Excluir paciente"),
            (0, "Retornar"),
        ])

    def pega_dados_paciente(self) -> dict:
        return self.formulario(
            "Dados do paciente",
            [("nome", "Nome", True),
             ("celular", "Celular com DDD", True),
             ("cpf", "CPF", True),
             ("data_nascimento", "Nascimento (dd/mm/aaaa)", True)],
            {"celular": lambda valor: self._valida_digitos(valor, (10, 11)),
             "cpf": lambda valor: self._valida_digitos(valor, (11,)),
             "data_nascimento": self._converte_data})

    def pega_cpf_responsavel(self) -> str | None:
        if not self.le_sim_nao(
                "Paciente menor de idade. Deseja informar um responsável agora?"):
            return None
        return self.le_cpf("CPF do responsável: ")

    def mostra_paciente(self, dados_paciente: dict) -> None:
        self.mostra_pacientes([dados_paciente])

    def mostra_pacientes(self, pacientes: list[dict],
                         continuar_operacao: bool = False) -> bool:
        return self.mostra_lista("Pacientes", [
            "Nome: {nome}\n"
            "CPF: {cpf}\n"
            "Celular: {celular}\n"
            "Nascimento: {nascimento} ({idade} anos)\n"
            "Responsável: {responsavel}".format(
                nome=paciente["nome"],
                cpf=paciente["cpf"],
                celular=paciente["celular"],
                nascimento=self.formata_data(
                    paciente["data_nascimento"]),
                idade=paciente["idade"],
                responsavel=paciente["responsavel"])
            for paciente in pacientes], continuar_operacao)

    def seleciona_paciente(self) -> str:
        return self.le_cpf("CPF do paciente que deseja selecionar: ")
