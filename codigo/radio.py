from equipamento import Equipamento


class Radio(Equipamento):
    def __init__(self, marca: str, modelo: str,
                 frequencia: str, tipo_radio: str):
        super().__init__(marca, modelo)
        self.set_frequencia(frequencia)
        self.set_tipo_radio(tipo_radio)

    def get_frequencia(self) -> str:
        return self.__frequencia

    def get_tipo_radio(self) -> str:
        return self.__tipo_radio

    def set_frequencia(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("A frequência é obrigatória.")
        self.__frequencia = valor.strip()

    def set_tipo_radio(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O tipo de rádio é obrigatório.")
        self.__tipo_radio = valor.strip()

    def exibir_dados(self) -> str:
        return str(self)

    def __str__(self) -> str:
        return (f"{super().__str__()}\nFrequência: {self.__frequencia}\n"
                f"Tipo de rádio: {self.__tipo_radio}")
