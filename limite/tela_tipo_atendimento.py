from limite.tela_abstrata import TelaAbstrata


class TelaTipoAtendimento(TelaAbstrata):
    def tela_opcoes(self) -> int:
        return self.menu("Tipos de atendimento", [
            (1, "Incluir tipo"),
            (2, "Alterar tipo"),
            (3, "Listar tipos"),
            (4, "Excluir tipo"),
            (0, "Retornar"),
        ])

    def pega_dados_tipo(self) -> dict:
        return self.formulario(
            "Dados do tipo de atendimento",
            [("nome", "Nome", True),
             ("descricao", "Descrição", False)])

    def mostra_tipo(self, dados_tipo: dict) -> None:
        self.mostra_mensagem(
            "TIPO DE ATENDIMENTO {codigo}\n"
            "Nome: {nome}\n"
            "Descrição: {descricao}".format(
                codigo=dados_tipo["codigo"],
                nome=dados_tipo["nome"],
                descricao=dados_tipo["descricao"] or "-"))

    def seleciona_tipo(self) -> int:
        return self.le_num_inteiro(
            "Código do tipo que deseja selecionar: ")
