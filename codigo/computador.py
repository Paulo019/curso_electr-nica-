from equipamento import Equipamento


class Computador(Equipamento):
    def __init__(self, marca: str, modelo: str, processador: str,
                 memoria_ram: int, sistema_operativo: str):
        super().__init__(marca, modelo)
        self.set_processador(processador)
        self.set_memoria_ram(memoria_ram)
        self.set_sistema_operativo(sistema_operativo)

    def get_processador(self) -> str:
        return self.__processador

    def get_memoria_ram(self) -> int:
        return self.__memoria_ram

    def get_sistema_operativo(self) -> str:
        return self.__sistema_operativo

    def set_processador(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O processador é obrigatório.")
        self.__processador = valor.strip()

    def set_memoria_ram(self, valor: int) -> None:
        numero = int(valor)
        if numero <= 0:
            raise ValueError("A memória RAM deve ser superior a zero.")
        self.__memoria_ram = numero

    def set_sistema_operativo(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O sistema operativo é obrigatório.")
        self.__sistema_operativo = valor.strip()

    def exibir_dados(self) -> str:
        return str(self)

    def __str__(self) -> str:
        return (f"{super().__str__()}\nProcessador: {self.__processador}\n"
                f"Memória RAM: {self.__memoria_ram} GB\n"
                f"Sistema operativo: {self.__sistema_operativo}")
