from limite.tela_abstrata import TelaAbstrata


class TelaSistema(TelaAbstrata):
    def tela_opcoes(self) -> int:
        return self.menu("Sistema de Clínicas", [
            (1, "Pacientes"),
            (2, "Profissionais de saúde"),
            (3, "Clínicas"),
            (4, "Tipos de atendimento"),
            (5, "Atendimentos"),
            (6, "Procedimentos realizados"),
            (7, "Pagamentos"),
            (8, "Relatórios"),
            (0, "Finalizar sistema"),
        ])
