from account import BankAccount
from user import UserAccount

bank_account = BankAccount("123456", 1000.0)
print(bank_account)

bank_account.deposit(500.0)
print(bank_account)

user_account = UserAccount("Alice", 30, "123.456.789-00", "Rua Exemplo, 123")
print(user_account)