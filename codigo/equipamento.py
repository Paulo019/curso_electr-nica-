from abc import ABC, abstractmethod


class Equipamento(ABC):
    def __init__(self, marca: str, modelo: str):
        self.set_marca(marca)
        self.set_modelo(modelo)

    def get_marca(self) -> str:
        return self.__marca

    def get_modelo(self) -> str:
        return self.__modelo

    def set_marca(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("A marca é obrigatória.")
        self.__marca = valor.strip()

    def set_modelo(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O modelo é obrigatório.")
        self.__modelo = valor.strip()

    @abstractmethod
    def exibir_dados(self) -> str:
        pass

    def __str__(self) -> str:
        return f"Marca: {self.__marca}\nModelo: {self.__modelo}"
