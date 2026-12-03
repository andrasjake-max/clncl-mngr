import pickle
from abc import ABC, abstractmethod


class DAO(ABC):
    @abstractmethod
    def __init__(self, datasource: str = "") -> None:
        self.__datasource = datasource
        self.__cache = {}
        try:
            self.__load()
        except FileNotFoundError:
            self.__dump()

    def __dump(self) -> None:
        with open(self.__datasource, "wb") as arquivo:
            pickle.dump(self.__cache, arquivo)

    def __load(self) -> None:
        with open(self.__datasource, "rb") as arquivo:
            self.__cache = pickle.load(arquivo)

    def add(self, key: int | str, obj: object) -> None:
        self.__cache[key] = obj
        self.__dump()

    def update(self, key: int | str, obj: object) -> None:
        try:
            if self.__cache[key] is not None:
                self.__cache[key] = obj
                self.__dump()
        except KeyError:
            pass

    def get(self, key: int | str) -> object | None:
        try:
            return self.__cache[key]
        except KeyError:
            return None

    def remove(self, key: int | str) -> None:
        try:
            self.__cache.pop(key)
            self.__dump()
        except KeyError:
            pass

    def get_all(self) -> list:
        return list(self.__cache.values())
