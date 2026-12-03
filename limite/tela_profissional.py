from limite.tela_abstrata import TelaAbstrata


class TelaProfissional(TelaAbstrata):
    def tela_opcoes(self) -> int:
        return self.menu("Profissionais de saúde", [
            (1, "Incluir profissional"),
            (2, "Alterar profissional"),
            (3, "Listar profissionais"),
            (4, "Excluir profissional"),
            (0, "Retornar"),
        ])

    def pega_dados_profissional(self) -> dict:
        return self.formulario(
            "Dados do profissional",
            [("nome", "Nome", True),
             ("celular", "Celular com DDD", True),
             ("cpf", "CPF", True),
             ("especialidade", "Especialidade", True),
             ("registro_profissional", "Registro profissional", True)],
            {"celular": lambda valor: self.converte_digitos(
                valor, (10, 11)),
             "cpf": lambda valor: self.converte_digitos(valor, (11,))})

    def mostra_profissional(self, dados_profissional: dict) -> None:
        self.mostra_profissionais([dados_profissional])

    def mostra_profissionais(self, profissionais: list[dict],
                             continuar_operacao: bool = False) -> bool:
        return self.mostra_lista("Profissionais de saúde", [
            "PROFISSIONAL\n"
            "Nome: {nome}\n"
            "CPF: {cpf}\n"
            "Celular: {celular}\n"
            "Especialidade: {especialidade}\n"
            "Registro: {registro}".format(
                nome=dados_profissional["nome"],
                cpf=dados_profissional["cpf"],
                celular=dados_profissional["celular"],
                especialidade=dados_profissional["especialidade"],
                registro=dados_profissional["registro_profissional"])
            for dados_profissional in profissionais], continuar_operacao)

    def seleciona_profissional(self) -> str:
        return self.le_cpf(
            "CPF do profissional que deseja selecionar: ")
