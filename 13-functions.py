def greet(surname: str, age: int = 18):
    print(f"Hi, my name is {name} {surname}" +
          f" and I'm {age} years old!!")

name: str = "Oriol"    

greet("Tinoco", 27) # Hi Oriol Tinoco!!
greet("Tinoco") # Hi Oriol Tinoco!!

"""
Hi, my name is Oriol Tinoco and I'm 27 years old!!
Hi, my name is Oriol Tinoco and I'm 18 years old!!
"""

def add(num01: int, num02: int):
    print(f"{num01} + {num02} = {num01 + num02}")
    
num1: int = int(input("First number: "))
num2: int = int(input("Last number: "))

add(num1, num2)

"""
First number: 3
Last number: 6
3 + 6 = 9
"""

def calculator(operator: str, num01: int, num02: int):
    total:float = 0.
    msg: str = ""
    
    match operator:
        case "+": total = num01 + num02
        case "*": total = num01 * num02
        case "/": total = num01 / num02
        case _: 
            print(f"❌ \"{operator}\": Invalid operation")
            return
    
    print(f"✅ {num01} {operator} {num02} = {f'{int(total)}' if total == int(total) else f'{total:.2f}'}") 
      
calculator("-", 5, 3)
calculator("/", 4, 7)
calculator("/", 4, 2)

"""
❌ "-": Invalid operation
✅ 4 / 7 = 0.57
✅ 4 / 2 = 2
"""