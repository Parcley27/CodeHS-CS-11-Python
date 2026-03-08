# This program simulates a single transaction -
# either a deposit or a withdrawal - at a bank.

accountBalance = 1000

transactionType = input("Withdrawal or deposit? ")

if transactionType == "withdrawal":
    amountToWithdrawal = int(input("Amount to withdrawal: $"))
    
    if amountToWithdrawal < accountBalance:
        print(f"""Old balance: {accountBalance}""")
        
        accountBalance -= amountToWithdrawal
        
        print(f"""Current balance: {accountBalance}""")
    
    else:
        #print("Request witdrawl is larger than account balance.")
        print("You cannot have a negative balance!")

elif transactionType == "deposit":
    amountToDeposit = int(input("Amount to deposit: $"))
    
    print(f"""Old balance: {accountBalance}""")
    
    accountBalance += amountToDeposit
    
    print(f"""Current balance: {accountBalance}""")

else:
    print("Invalid transaction")