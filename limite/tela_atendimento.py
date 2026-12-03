from limite.tela_abstrata import TelaAbstrata


class TelaAtendimento(TelaAbstrata):
    def tela_opcoes(self) -> int:
        return self.menu("Atendimentos", [
            (1, "Agendar atendimento"),
            (2, "Alterar atendimento"),
            (3, "Listar atendimentos"),
            (4, "Excluir atendimento"),
            (0, "Retornar"),
        ])

    def pega_dados_atendimento(self) -> dict:
        return self.formulario(
            "Dados do atendimento",
            [("codigo_clinica", "Código da clínica", True),
             ("cpf_paciente", "CPF do paciente", True),
             ("cpf_profissional", "CPF do profissional", True),
             ("codigo_tipo", "Código do tipo de atendimento", True),
             ("data", "Data (dd/mm/aaaa)", True),
             ("hora_inicio", "Horário de início (hh:mm)", True),
             ("hora_fim", "Horário de fim (hh:mm)", True),
             ("valor", "Valor (R$)", True)],
            {"codigo_clinica": self.converte_inteiro,
             "cpf_paciente": lambda valor: self.converte_digitos(
                 valor, (11,)),
             "cpf_profissional": lambda valor: self.converte_digitos(
                 valor, (11,)),
             "codigo_tipo": self.converte_inteiro,
             "data": self.converte_data,
             "hora_inicio": self.converte_hora,
             "hora_fim": self.converte_hora,
             "valor": self.converte_valor})

    def mostra_atendimento(self, dados_atendimento: dict) -> None:
        self.mostra_atendimentos([dados_atendimento])

    def mostra_atendimentos(self, atendimentos: list[dict],
                            continuar_operacao: bool = False) -> bool:
        return self.mostra_lista("Atendimentos", [
            self._formata_atendimento(atendimento)
            for atendimento in atendimentos], continuar_operacao)

    def _formata_atendimento(self, dados_atendimento: dict) -> str:
        return (
            "ATENDIMENTO {codigo}\n"
            "Clínica: {clinica}\n"
            "Paciente: {paciente}\n"
            "Profissional: {profissional}\n"
            "Tipo: {tipo}\n"
            "Data e horário: {data}, {inicio} - {fim}\n"
            "Valor do atendimento: {valor}\n"
            "Procedimentos: {quantidade}\n"
            "Valor total: {total}\n"
            "Valor restante: {restante}".format(
                codigo=dados_atendimento["codigo"],
                clinica=dados_atendimento["clinica"],
                paciente=dados_atendimento["paciente"],
                profissional=dados_atendimento["profissional"],
                tipo=dados_atendimento["tipo"],
                data=self.formata_data(dados_atendimento["data"]),
                inicio=self.formata_hora(
                    dados_atendimento["hora_inicio"]),
                fim=self.formata_hora(dados_atendimento["hora_fim"]),
                valor=self.formata_valor(dados_atendimento["valor"]),
                quantidade=dados_atendimento["qtd_procedimentos"],
                total=self.formata_valor(
                    dados_atendimento["valor_total"]),
                restante=self.formata_valor(
                    dados_atendimento["valor_restante"])))

    def seleciona_atendimento(self) -> int:
        return self.le_num_inteiro(
            "Código do atendimento que deseja selecionar: ")
