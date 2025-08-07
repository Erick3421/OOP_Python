from OOP.user import UserAccount
from OOP.account import BankAccount

list_users: list[UserAccount] = []
list_account_bank: list[BankAccount] = []

class Bank:
    def exibir_menu() -> None:
        print("1. Cadastrar Usuário")
        print("2. Criar Conta Bancária")
        print("3. Depositar Saldo")
        print("4. Sacar Saldo")
        print("5. Verificar Saldo")
        print("6. Listar Usuários")
        print("7. Sair")
    
    def cadastrar_usuario(nome: str, idade: int, cpf: str, endereco: str) -> None:
        create_account = UserAccount(nome, idade, cpf, endereco)
        list_users.append(create_account)
        print(f"Usuário {nome} cadastrado com sucesso!")
    
    def criar_conta_bancaria(agencia: int, numero_conta: int, cpf: str) -> None:
        create_bank_account = BankAccount(agencia, numero_conta, cpf)
        list_account_bank.append(create_bank_account)
        print(f"Conta bancária criada com CPF {cpf}.")

    