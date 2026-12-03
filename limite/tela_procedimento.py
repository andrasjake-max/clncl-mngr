from limite.tela_abstrata import TelaAbstrata


class TelaProcedimento(TelaAbstrata):
    def tela_opcoes(self) -> int:
        return self.menu("Procedimentos realizados", [
            (1, "Registrar procedimento"),
            (2, "Alterar procedimento"),
            (3, "Listar procedimentos"),
            (4, "Excluir procedimento"),
            (0, "Retornar"),
        ])

    def pega_dados_procedimento(self) -> dict:
        return self.formulario(
            "Dados do procedimento",
            [("descricao", "Descrição", True),
             ("custo", "Custo (R$)", True),
             ("cpf_profissional", "CPF do profissional responsável", True)],
            {"custo": self.converte_valor,
             "cpf_profissional": lambda valor: self.converte_digitos(
                 valor, (11,))})

    def mostra_procedimento(self, dados_procedimento: dict) -> None:
        self.mostra_procedimentos([dados_procedimento])

    def mostra_procedimentos(self, procedimentos: list[dict],
                             continuar_operacao: bool = False) -> bool:
        return self.mostra_lista("Procedimentos realizados", [
            "ATENDIMENTO {atendimento} / PROCEDIMENTO {codigo}\n"
            "Descrição: {descricao}\n"
            "Custo: {custo}\n"
            "Profissional: {profissional}".format(
                atendimento=dados_procedimento["codigo_atendimento"],
                codigo=dados_procedimento["codigo"],
                descricao=dados_procedimento["descricao"],
                custo=self.formata_valor(dados_procedimento["custo"]),
                profissional=dados_procedimento["profissional"])
            for dados_procedimento in procedimentos], continuar_operacao)

    def seleciona_atendimento(self) -> int:
        return self.le_num_inteiro("Código do atendimento: ")

    def seleciona_procedimento(self) -> int:
        return self.le_num_inteiro("Código do procedimento: ")
