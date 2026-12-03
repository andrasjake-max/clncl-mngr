from persistencia.dao import DAO
from entidade.pagamento import Pagamento


class PagamentoDAO(DAO):
    def __init__(self) -> None:
        super().__init__("pagamentos.pkl")

    def add(self, pagamento: Pagamento) -> None:
        if (isinstance(pagamento, Pagamento)
                and isinstance(pagamento.codigo, int)):
            super().add(pagamento.codigo, pagamento)

    def update(self, pagamento: Pagamento) -> None:
        if (isinstance(pagamento, Pagamento)
                and isinstance(pagamento.codigo, int)):
            super().update(pagamento.codigo, pagamento)

    def get(self, key: int) -> Pagamento | None:
        if isinstance(key, int):
            return super().get(key)
        return None

    def remove(self, key: int) -> None:
        if isinstance(key, int):
            super().remove(key)
