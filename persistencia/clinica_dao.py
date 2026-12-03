from persistencia.dao import DAO
from entidade.clinica import Clinica


class ClinicaDAO(DAO):
    def __init__(self) -> None:
        super().__init__("clinicas.pkl")

    def add(self, clinica: Clinica) -> None:
        if (isinstance(clinica, Clinica)
                and isinstance(clinica.codigo, int)):
            super().add(clinica.codigo, clinica)

    def update(self, clinica: Clinica) -> None:
        if (isinstance(clinica, Clinica)
                and isinstance(clinica.codigo, int)):
            super().update(clinica.codigo, clinica)

    def get(self, key: int) -> Clinica | None:
        if isinstance(key, int):
            return super().get(key)
        return None

    def remove(self, key: int) -> None:
        if isinstance(key, int):
            super().remove(key)
