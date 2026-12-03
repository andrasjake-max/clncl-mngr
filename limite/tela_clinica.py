from datetime import datetime, time

from limite.tela_abstrata import TelaAbstrata


class TelaClinica(TelaAbstrata):
    @staticmethod
    def _converte_hora(valor: str) -> time:
        try:
            return datetime.strptime(valor, "%H:%M").time()
        except ValueError as erro:
            raise ValueError("Use o formato hh:mm.") from erro

    def tela_opcoes(self) -> int:
        return self.menu("Clínicas", [
            (1, "Incluir clínica"),
            (2, "Alterar clínica"),
            (3, "Listar clínicas"),
            (4, "Excluir clínica"),
            (5, "Vincular profissional à clínica"),
            (6, "Desvincular profissional da clínica"),
            (0, "Retornar"),
        ])

    def pega_dados_clinica(self) -> dict:
        return self.formulario(
            "Dados da clínica",
            [("nome", "Nome", True),
             ("cidade", "Cidade", True),
             ("descricao", "Descrição", False),
             ("horario_abertura", "Abertura (hh:mm)", True),
             ("horario_fechamento", "Fechamento (hh:mm)", True)],
            {"horario_abertura": self._converte_hora,
             "horario_fechamento": self._converte_hora})

    def mostra_clinica(self, dados_clinica: dict) -> None:
        self.mostra_clinicas([dados_clinica])

    def mostra_clinicas(self, clinicas: list[dict],
                        continuar_operacao: bool = False) -> bool:
        return self.mostra_lista(
            "Clínicas", [self._formata_clinica(c) for c in clinicas],
            continuar_operacao)

    def _formata_clinica(self, dados_clinica: dict) -> str:
        profissionais = dados_clinica["profissionais"]
        return (
            "CLÍNICA {codigo}\n"
            "Nome: {nome}\n"
            "Cidade: {cidade}\n"
            "Descrição: {descricao}\n"
            "Funcionamento: {abertura} às {fechamento}\n"
            "Profissionais: {profissionais}".format(
                codigo=dados_clinica["codigo"],
                nome=dados_clinica["nome"],
                cidade=dados_clinica["cidade"],
                descricao=dados_clinica["descricao"] or "-",
                abertura=self.formata_hora(
                    dados_clinica["horario_abertura"]),
                fechamento=self.formata_hora(
                    dados_clinica["horario_fechamento"]),
                profissionais=", ".join(profissionais)
                if profissionais else "nenhum"))

    def seleciona_clinica(self) -> int:
        return self.le_num_inteiro(
            "Código da clínica que deseja selecionar: ")

    def seleciona_profissional(self) -> str:
        return self.le_cpf("CPF do profissional: ")
