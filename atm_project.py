Balance = 20000

print("1. Check BAlance")
print("2.  Deposit")
print("3.  Withdraw")
print("4.  Exit")

choice = int(input("Enter"))

if choice == 1:
    print(f"your current bslsncr is : {Balance}")

elif choice == 2:
        amount = float(input("Enter amount"))
        Balance += amount
        print("Deposit Successful")
        print("---------------------------------------------------------")
        print(f"you have successfully deposited : {amount}.")
        print(f"you current balance is : {Balance}")

elif choice == 3:
      amount = float(input("Enter amount"))
      Balance -= amount
      print ("Withdrawer Successful")
      print("------------------------------------------------------------")
      print(f"{amount} have been deducted from your account")
      print(f"Your current Balance is : {Balance}")

elif choice == 4:
      print("Thanks For Banking With Us")

else:
      print("Invalid Input")