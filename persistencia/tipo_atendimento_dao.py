from persistencia.dao import DAO
from entidade.tipo_atendimento import TipoAtendimento


class TipoAtendimentoDAO(DAO):
    def __init__(self) -> None:
        super().__init__("tipos_atendimento.pkl")

    def add(self, tipo: TipoAtendimento) -> None:
        if (isinstance(tipo, TipoAtendimento)
                and isinstance(tipo.codigo, int)):
            super().add(tipo.codigo, tipo)

    def update(self, tipo: TipoAtendimento) -> None:
        if (isinstance(tipo, TipoAtendimento)
                and isinstance(tipo.codigo, int)):
            super().update(tipo.codigo, tipo)

    def get(self, key: int) -> TipoAtendimento | None:
        if isinstance(key, int):
            return super().get(key)
        return None

    def remove(self, key: int) -> None:
        if isinstance(key, int):
            super().remove(key)
