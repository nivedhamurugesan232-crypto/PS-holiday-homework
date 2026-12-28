amount=int(input())
withdrawal=int(input())
balance=0
if withdrawal<=amount:
    balance=amount-withdrawal
    print(balance)
else:
    print("insufficient balance")