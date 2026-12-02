from customer import Customer
from account import Account
import random

option: int = -1
name: str = ""
pin: str = ""
msg: str = ""
customers: list[Customer] = []

def createClient(name: str, pin: int) -> str:
    global customers
    customer: Customer = Customer(name, pin)
    customers.append(customer)
    return f"✅ Customer created successfully with the PIN {pin}"

def customerIdx(name: str, pin: int) -> int:
    for idx in range(len(customers)):
        if customers[idx].getName() == name and customers[idx].getPin() == pin: return idx
        
    return -1
    
def showCustomer(name: str, pin: int) -> str:
    global msg
    idx: int = customerIdx(name, pin)
        
    if idx == -1:
        msg = "❌ Invalid name or PIN"
    else:
        msg = str(customers[idx])
        
    return msg
    
def removeCustomer(name: str, pin: int) -> str:
    global msg
    idx: int = customerIdx(name, pin)
        
    if idx == -1:
        msg = "❌ Invalid name or PIN"
    else:
        customers.pop(idx)
        msg = "✅ Customer removed successfully"
        
    return msg
    
def createAccount(name: str, pin: str) -> str:
    global msg
    idx: int = customerIdx(name, pin)
        
    if idx == -1:
        msg = "❌ Invalid name or PIN"
    else:
        customer: Customer = customers[idx]
        accountNumber: int = int(input("Account number: "))
        account: Account = Account()
        customer.setAccount(account)
        msg = "✅ Customer removed successfully"

def deposit() -> str: return ""
def withdraw() -> str: return ""

while option != 0:
    option = int(input("Welcome to CiberBank\n" +
    "1.- Create customer\n" +
    "2.- Show customer\n" +
    "3.- Remove customer\n" +
    "4.- Create account\n" +
    "5.- Deposit money\n" +
    "6.- Withdraw money\n" +
    "0.- Exit\n"))
    
    match option:
        case 1:
            name = input("Name: ")
            pin = random.randint(1000, 9999)
            msg = createClient(name, pin)
        case 2:
            name = input("Name: ")
            pin = int(input("PIN: "))
            msg = showCustomer(name, pin)
        case 3:
            name = input("Name: ")
            pin = int(input("PIN: "))
            msg = removeCustomer(name, pin)
        case 4:
            name = input("Name: ")
            pin = int(input("PIN: "))
            msg = createAccount(name, pin)
        case 5:
            name = input("Name: ")
            pin = int(input("PIN: "))
            accountNumber = int(input("Account number: "))
            value = int(input("Account number: "))
            msg = deposit(name, pin, accountNumber, value)
        case 6:
            name = input("Name: ")
            pin = int(input("PIN: "))
            accountNumber = int(input("Account number: "))
            value = int(input("Account number: "))
            msg = withdraw(name, pin, accountNumber, value)
        case 0:
            msg = "Exit"
        case _:
            msg = "❌ Valid options range from 0 to 3"

    print(msg)