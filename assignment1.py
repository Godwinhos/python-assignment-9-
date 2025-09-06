import random
class BankAaccount:
    promo = 2000
    def __init__(self, name,amt, haspromo =False, email=None, phone= None ):
        if haspromo:
            amt += self.promo
        self.account_name = name
        self.account_balance = amt
        self.account_number = random.randint(1000000000,9000000000)
        self.email = email
        self.phone = phone
    def notification(self,message):
        if self.email:
            print(f"{self.email} and message is {message}")
        elif self.phone:
            print(f"{self.phone} and the message is {message}")
        else:
            print("no contact available")
    def deposit(self,amount):
        self.account_balance += amount
        noty =f"amount: {amount} and your balance: {self.account_balance}"
        self.notification(noty)
        return noty
    def withdraw(self, amount):
        if self.account_balance >= amount:
            self.account_balance -= amount
            noty= f"amount: {amount} and your balance:{self.account_balance}"
            self.notification(noty)
            return noty
        else:
            noty= "excede amount"
            self.notification(noty)
            return noty 

    def transfer(self,recipient, amount):
        if self.account_balance >= amount:
            self.account_balance -= amount
            recipient.account_balance += amount
            noty = f"transferred: {amount}, and balance is {self.account_balance}"
            self.notification(noty)
            return noty
        else:
            noty = "insufficent funds"
            self.notification(noty)
            return noty

ab = BankAaccount("ab", 1000, True, "godwin@gmail.com", 9075846511)
jc = BankAaccount("ab", 2000, 70436511)
    
print(ab.deposit(100)) 
print(ab.withdraw(1000))
print(ab.transfer(jc,1000))
#print(ab.notification)

