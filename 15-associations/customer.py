from account import Account

class Customer():
    def __init__(self, name: str, pin: int):
        self.__name = name
        self.__pin = pin
        self.__balance = 0
        self.__accounts = []
    
    def getName(self) -> str: return self.__name
    def getPin(self) -> str: return self.__pin
    def getAccounts(self) -> list[Account]: return self.__accounts
    
    def setName(self, name: str) -> None: self.__name = name
    def setPin(self, pin: int) -> None: self.__pin = pin
    def setPin(self, account: Account) -> None: self.__accounts.append(account)
    
    # General methods
    
    # Propietary methods
    def __str__(self): 
        resp: str = ""
        for account in self.__accounts:
            resp += (str(account) + "\n")
            
        return (f"I am the customer {self.__name}, with the PIN {self.__pin} " +
        f", and an account of {self.__balance} and I have the accounts:\n." +
        resp)
    
        