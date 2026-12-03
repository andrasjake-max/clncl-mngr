from persistencia.dao import DAO
from entidade.atendimento import Atendimento


class AtendimentoDAO(DAO):
    def __init__(self) -> None:
        super().__init__("atendimentos.pkl")

    def add(self, atendimento: Atendimento) -> None:
        if (isinstance(atendimento, Atendimento)
                and isinstance(atendimento.codigo, int)):
            super().add(atendimento.codigo, atendimento)

    def update(self, atendimento: Atendimento) -> None:
        if (isinstance(atendimento, Atendimento)
                and isinstance(atendimento.codigo, int)):
            super().update(atendimento.codigo, atendimento)

    def get(self, key: int) -> Atendimento | None:
        if isinstance(key, int):
            return super().get(key)
        return None

    def remove(self, key: int) -> None:
        if isinstance(key, int):
            super().remove(key)
