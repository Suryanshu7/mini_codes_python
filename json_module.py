balance = 0.0

kyc_document = {}

# balance is a global variable
def check_balance():
    print("Checking your balance")
    print("=============================")
    print(f"Your Total balance is {balance}")
    print("=============================")
    return check_balance

    pass


def deposit(amount):
    global balance
    if amount >= 0:
        balance += amount
    else:
        print("Cannot deposit negative amount")
        print("=============================")
    # dip = int(input("How much money sre you deposit?:"))
    # print(f"Your deposit is {dip}, Please check your balance")
    pass


def withdraw(withdraws_amount):
    global balance
    if withdraws_amount <= 0:
        balance -= withdraws_amount
    elif withdraws_amount > balance:
        print("=============================")
        print("cannot withdraw. insufficient balance.")
        print("=============================")
    else:
        balance -= withdraws_amount
        print("=============================")
        print(f"Your Total balance is {balance}")
        print("=============================")
        # print("Cannot withdraw negative amount or zero amount")

    # pass
def update_kyc(docs):
    global kyc_document
    kyc_document.update(docs)
    pass

def check_kyc():
    if len(kyc_document) == 0:
        print("No KYC documents found")
    else:
        for docs in kyc_document:
            print(f"{docs}: {kyc_document[docs]}")
    #for docs in kyc_document:
        #print(f"{docs}: {kyc_document[docs]}")

if __name__ == "__main__":
    print("=============================")
    print("Welcome to Simple Banking App")
    print("=============================")

while True:
    print("1. Check your balance")
    print("2. Deposit An Amount")
    print("3. Withdraw An Amount")
    print("4. Check KYC")
    print("5. Update KYC")
    print("6. Exit")
    print("=============================")
    choice = int(input("Enter Your Choice(1-6):"))

    print("=============================")
    if choice == 1:
        check_balance()
    elif choice == 2:
        print("=============================")
        amt = float(input("How much money Are you depositing?:"))
        deposit(amt)
        print(f"Amount {amt} is deposited.\nPlease check your balance")
        print("=============================")

    elif choice == 3:
        print("=============================")
        withdraw_amount = float(input("How much money Are you withdrawing?:"))
        print("=============================")
        withdraw(withdraw_amount)
        print(f"Amount {withdraw_amount} is withdraw successfully.\nPlease check your balance")
    elif choice == 4:
         check_kyc()
    elif choice == 5:
        kyc_docs =  {}
        n_documents = int(input("Enter the number of documents you want to add:\t"))
        for i in range(n_documents):
            key = input("Enter the document type:\t")
            value = input("Enter the document number:\t")
            kyc_docs[key] = value
            update_kyc(kyc_docs)
            print("KYC Updated!!!")
    elif choice == 6:
        print("=============================")
        print("Quiting have a nice day.\nThank you for your time and we are allways to help you")
        print("=============================")
        break
    else:
        print("=============================")
        print("Invalid Choice!!! Re-try")
        print("=============================")

print()
