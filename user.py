class UserAccount:
    def __init__(self, name: str, age: int, cpf: str, address: str):
        self.name = name
        self.age = age
        self.cpf = cpf
        self.address = address

    def __str__(self) -> str:
        return f"Usuário: {self.name}\nIdade: {self.age}\nCPF: {self.cpf}\nEndereço: {self.address}"