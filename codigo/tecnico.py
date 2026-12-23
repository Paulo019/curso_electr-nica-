class Tecnico:
    def __init__(self, nome: str, telefone: str,
                 especialidade: str, nivel_experiencia: str):
        self.set_nome(nome)
        self.set_telefone(telefone)
        self.set_especialidade(especialidade)
        self.set_nivel_experiencia(nivel_experiencia)

    def get_nome(self) -> str:
        return self.__nome

    def get_telefone(self) -> str:
        return self.__telefone

    def get_especialidade(self) -> str:
        return self.__especialidade

    def get_nivel_experiencia(self) -> str:
        return self.__nivel_experiencia

    def set_nome(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O nome do técnico é obrigatório.")
        self.__nome = valor.strip()

    def set_telefone(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O telefone é obrigatório.")
        self.__telefone = valor.strip()

    def set_especialidade(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("A especialidade é obrigatória.")
        self.__especialidade = valor.strip()

    def set_nivel_experiencia(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O nível de experiência é obrigatório.")
        self.__nivel_experiencia = valor.strip()

    def exibir_dados(self) -> str:
        return str(self)

    def __str__(self) -> str:
        return (f"Nome: {self.__nome}\nTelefone: {self.__telefone}\n"
                f"Especialidade: {self.__especialidade}\n"
                f"Nível de experiência: {self.__nivel_experiencia}")
