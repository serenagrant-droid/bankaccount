class BankAccount:
    def __init__(self):
        self.first_name = ""
        self.last_name = ""
        self.account_id = 0
        self.balance = 0.0

    # Deposit method
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

    # Withdrawal method
    def withdrawal(self, amount):
        if amount > 0:
            self.balance -= amount

    # Setters and getters
    def set_first_name(self, first_name):
        self.first_name = first_name

    def get_first_name(self):
        return self.first_name

    def set_last_name(self, last_name):
        self.last_name = last_name

    def get_last_name(self):
        return self.last_name

    def set_account_id(self, account_id):
        self.account_id = account_id

    def get_account_id(self):
        return self.account_id

    def get_balance(self):
        return self.balance

    # Account summary
    def account_summary(self):
        print("Account Holder:", self.first_name, self.last_name)
        print("Account ID:", self.account_id)
        print(f"Balance: ${self.balance:.2f}")
