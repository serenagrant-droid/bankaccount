from bank_account import BankAccount

class CheckingAccount(BankAccount):
    OVERDRAFT_FEE = 30.00

    def __init__(self, interest_rate):
        super().__init__()
        self.interest_rate = interest_rate

    # Process withdrawal with overdraft fee
    def process_withdrawal(self, amount):
        self.balance -= amount

        if self.balance < 0:
            self.balance -= self.OVERDRAFT_FEE
            print("Overdraft occurred. A $30 fee has been assessed.")

        print(f"Current Balance: ${self.balance:.2f}")

    # Display account information
    def display_account(self):
        self.account_summary()
        print(f"Interest Rate: {self.interest_rate}%")
