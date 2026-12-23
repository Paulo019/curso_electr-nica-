from equipamento import Equipamento


class Televisao(Equipamento):
    def __init__(self, marca: str, modelo: str,
                 tipo_ecra: str, polegadas: float):
        super().__init__(marca, modelo)
        self.set_tipo_ecra(tipo_ecra)
        self.set_polegadas(polegadas)

    def get_tipo_ecra(self) -> str:
        return self.__tipo_ecra

    def get_polegadas(self) -> float:
        return self.__polegadas

    def set_tipo_ecra(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O tipo de ecrã é obrigatório.")
        self.__tipo_ecra = valor.strip()

    def set_polegadas(self, valor: float) -> None:
        numero = float(valor)
        if numero <= 0:
            raise ValueError("As polegadas devem ser superiores a zero.")
        self.__polegadas = numero

    def exibir_dados(self) -> str:
        return str(self)

    def __str__(self) -> str:
        return (f"{super().__str__()}\nTipo de ecrã: {self.__tipo_ecra}\n"
                f"Polegadas: {self.__polegadas:g}")
