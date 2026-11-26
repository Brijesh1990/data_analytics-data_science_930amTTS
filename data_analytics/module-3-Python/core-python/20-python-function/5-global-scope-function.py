# access balance as global scope
balance=15000
def atm():
    global balance
    print("my bank balance is :",balance)
atm()