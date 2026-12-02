class Account:
    def __int__(self, number: int):
        self.__number = number
        self.__balance = 0
        
    def getNumber(self) -> int: return self.__number
    def getBalance(self) -> int: return self.__balance
    
    def setNumber(self, number) -> None: self.__number = number
    def setBalance(self, balance) -> None: self.__balance = balance
    
    def deposit(self, value) -> None: self.__balance += value
    def withdraw(self, value) -> None: self.__balance -= value