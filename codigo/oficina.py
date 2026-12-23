class Oficina:
    def __init__(self, nome: str = "ElectroTech, LDA",
                 endereco: str = "Benguela", telefone: str = "923000000",
                 email: str = "electrotech@gmail.com", nif: str = "5000000000"):
        self.set_nome(nome)
        self.set_endereco(endereco)
        self.set_telefone(telefone)
        self.set_email(email)
        self.set_nif(nif)

    def get_nome(self) -> str:
        return self.__nome

    def get_endereco(self) -> str:
        return self.__endereco

    def get_telefone(self) -> str:
        return self.__telefone

    def get_email(self) -> str:
        return self.__email

    def get_nif(self) -> str:
        return self.__nif

    def set_nome(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O nome da oficina é obrigatório.")
        self.__nome = valor.strip()

    def set_endereco(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O endereço é obrigatório.")
        self.__endereco = valor.strip()

    def set_telefone(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O telefone é obrigatório.")
        self.__telefone = valor.strip()

    def set_email(self, valor: str) -> None:
        if not isinstance(valor, str) or "@" not in valor:
            raise ValueError("Email inválido.")
        self.__email = valor.strip()

    def set_nif(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O NIF é obrigatório.")
        self.__nif = valor.strip()

    def exibir_dados(self) -> str:
        return (f"Nome: {self.__nome}\nEndereço: {self.__endereco}\n"
                f"Telefone: {self.__telefone}\nEmail: {self.__email}\n"
                f"NIF: {self.__nif}")

    def __str__(self) -> str:
        return self.exibir_dados()
