from persistencia.dao import DAO
from entidade.profissional_saude import ProfissionalSaude


class ProfissionalDAO(DAO):
    def __init__(self) -> None:
        super().__init__("profissionais.pkl")

    def add(self, profissional: ProfissionalSaude) -> None:
        if (isinstance(profissional, ProfissionalSaude)
                and isinstance(profissional.cpf, str)):
            super().add(profissional.cpf, profissional)

    def update(self, profissional: ProfissionalSaude) -> None:
        if (isinstance(profissional, ProfissionalSaude)
                and isinstance(profissional.cpf, str)):
            super().update(profissional.cpf, profissional)

    def get(self, key: str) -> ProfissionalSaude | None:
        if isinstance(key, str):
            return super().get(key)
        return None

    def remove(self, key: str) -> None:
        if isinstance(key, str):
            super().remove(key)
