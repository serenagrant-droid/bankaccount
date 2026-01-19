from checking_account import CheckingAccount

def main():
    account = CheckingAccount(2.5)

    account.set_first_name("Serena")
    account.set_last_name("Grant")
    account.set_account_id(1001)

    account.deposit(100.00)
    account.display_account()

    print("\nProcessing withdrawal of $150...")
    account.process_withdrawal(150.00)

    print("\nFinal Account Details:")
    account.display_account()

main()
