from persistencia.dao import DAO
from entidade.paciente import Paciente


class PacienteDAO(DAO):
    def __init__(self) -> None:
        super().__init__("pacientes.pkl")

    def add(self, paciente: Paciente) -> None:
        if (isinstance(paciente, Paciente)
                and isinstance(paciente.cpf, str)):
            super().add(paciente.cpf, paciente)

    def update(self, paciente: Paciente) -> None:
        if (isinstance(paciente, Paciente)
                and isinstance(paciente.cpf, str)):
            super().update(paciente.cpf, paciente)

    def get(self, key: str) -> Paciente | None:
        if isinstance(key, str):
            return super().get(key)
        return None

    def remove(self, key: str) -> None:
        if isinstance(key, str):
            super().remove(key)
