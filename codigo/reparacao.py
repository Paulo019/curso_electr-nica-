from cliente import Cliente
from tecnico import Tecnico
from equipamento import Equipamento


class Reparacao:
    ESTADOS = ("Pendente", "Em reparação", "Concluída", "Cancelada")

    def __init__(self, cliente: Cliente, tecnico: Tecnico,
                 equipamento: Equipamento, data: str, avaria: str,
                 diagnostico: str, custo: float):
        self.set_cliente(cliente)
        self.set_tecnico(tecnico)
        self.set_equipamento(equipamento)
        self.set_data(data)
        self.set_avaria(avaria)
        self.set_diagnostico(diagnostico)
        self.set_custo(custo)
        self.set_estado("Pendente")

    def get_cliente(self) -> Cliente:
        return self.__cliente

    def get_tecnico(self) -> Tecnico:
        return self.__tecnico

    def get_equipamento(self) -> Equipamento:
        return self.__equipamento

    def get_data(self) -> str:
        return self.__data

    def get_avaria(self) -> str:
        return self.__avaria

    def get_diagnostico(self) -> str:
        return self.__diagnostico

    def get_custo(self) -> float:
        return self.__custo

    def get_estado(self) -> str:
        return self.__estado

    def set_cliente(self, valor: Cliente) -> None:
        if not isinstance(valor, Cliente):
            raise TypeError("Cliente inválido.")
        self.__cliente = valor

    def set_tecnico(self, valor: Tecnico) -> None:
        if not isinstance(valor, Tecnico):
            raise TypeError("Técnico inválido.")
        self.__tecnico = valor

    def set_equipamento(self, valor: Equipamento) -> None:
        if not isinstance(valor, Equipamento):
            raise TypeError("Equipamento inválido.")
        self.__equipamento = valor

    def set_data(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("A data é obrigatória.")
        self.__data = valor.strip()

    def set_avaria(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("A descrição da avaria é obrigatória.")
        self.__avaria = valor.strip()

    def set_diagnostico(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O diagnóstico é obrigatório.")
        self.__diagnostico = valor.strip()

    def set_custo(self, valor: float) -> None:
        numero = float(valor)
        if numero < 0:
            raise ValueError("O custo não pode ser negativo.")
        self.__custo = numero

    def set_estado(self, valor: str) -> None:
        if valor not in self.ESTADOS:
            raise ValueError("Estado de reparação inválido.")
        self.__estado = valor

    def actualizar_diagnostico(self, diagnostico: str) -> None:
        self.set_diagnostico(diagnostico)

    def actualizar_estado(self, estado: str) -> None:
        self.set_estado(estado)

    def exibir_relatorio(self, oficina) -> None:
        print("\n========== RELATÓRIO DA REPARAÇÃO ==========")
        print(oficina.exibir_dados())
        print("\n========== DADOS DO CLIENTE ==========")
        print(self.__cliente)
        print("\n========== DADOS DO TÉCNICO ==========")
        print(self.__tecnico)
        print("\n========== DADOS DO EQUIPAMENTO ==========")
        print(self.__equipamento.exibir_dados())
        print("\n========== DADOS DA REPARAÇÃO ==========")
        print(self)

    def exibir_dados(self) -> str:
        return str(self)

    def __str__(self) -> str:
        return (f"Data: {self.__data}\nAvaria: {self.__avaria}\n"
                f"Diagnóstico: {self.__diagnostico}\n"
                f"Custo: {self.__custo:.2f} Kz\nEstado: {self.__estado}")
