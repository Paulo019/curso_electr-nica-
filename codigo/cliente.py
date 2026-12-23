class Cliente:
    def __init__(self, nome: str, telefone: str, email: str, endereco: str):
        self.set_nome(nome)
        self.set_telefone(telefone)
        self.set_email(email)
        self.set_endereco(endereco)

    def get_nome(self) -> str:
        return self.__nome

    def get_telefone(self) -> str:
        return self.__telefone

    def get_email(self) -> str:
        return self.__email

    def get_endereco(self) -> str:
        return self.__endereco

    def set_nome(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O nome é obrigatório.")
        self.__nome = valor.strip()

    def set_telefone(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O telefone é obrigatório.")
        self.__telefone = valor.strip()

    def set_email(self, valor: str) -> None:
        if not isinstance(valor, str) or "@" not in valor or "." not in valor.split("@")[-1]:
            raise ValueError("Email inválido.")
        self.__email = valor.strip()

    def set_endereco(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O endereço é obrigatório.")
        self.__endereco = valor.strip()

    def exibir_dados(self) -> str:
        return str(self)

    def __str__(self) -> str:
        return (f"Nome: {self.__nome}\nTelefone: {self.__telefone}\n"
                f"Email: {self.__email}\nEndereço: {self.__endereco}")
