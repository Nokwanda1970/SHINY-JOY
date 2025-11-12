correct_pin = "1234"
balance = 1000.0

attempts = 0
authenticated = False

while attempts < 3:
    pin = input("Enter PIN: ")
    if pin == correct_pin:
        authenticated = True
        break
    else:
        attempts += 1
        print("Incorrect PIN. Attempts left:", 3 - attempts)

if not authenticated:
    print("Card blocked. Too many incorrect attempts.")
    exit()


while True:
    print("\n--- ATM MENU ---")
    print("1. Check Balance")
    print("2. Withdraw Money")
    print("3. Deposit Money")
    print("4. Exit")

    choice = input("Select an option (1-4): ")

    if choice == "1":
        print("Current Balance:", balance)

    elif choice == "2":
        try:
            amount = float(input("Enter amount to withdraw: "))
            if amount <= 0:
                print("Amount must be positive.")
            elif amount > balance:
                print("Insufficient funds.")
            else:
                balance -= amount
                print("Withdrawal successful. New Balance:", balance)
        except ValueError:
            print("Invalid amount.")

    elif choice == "3":
        try:
            amount = float(input("Enter amount to deposit: "))
            if amount <= 0:
                print("Amount must be positive.")
            else:
                balance += amount
                print("Deposit successful. New Balance:", balance)
        except ValueError:
            print("Invalid amount.")

    elif choice == "4":
        print("Thank you. Goodbye.")
        break

    else:
        print("Invalid option. Choose 1–4.")






