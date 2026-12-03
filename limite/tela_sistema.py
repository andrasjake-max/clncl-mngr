from limite.tela_abstrata import TelaAbstrata


class TelaSistema(TelaAbstrata):
    def init_components(self) -> None:
        self.monta_menu("SISTEMA DE CLINICAS", {
            1: "Pacientes", 2: "Profissionais de saude", 3: "Clinicas",
            4: "Tipos de atendimento", 5: "Atendimentos",
            6: "Procedimentos realizados", 7: "Pagamentos",
            8: "Relatorios", 0: "Finalizar sistema"})
