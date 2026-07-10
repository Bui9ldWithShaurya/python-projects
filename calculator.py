def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b

print("====simple calculator=====")

num1=int(input("enter first number"))
num2=int(input("enter second number"))

print("choose the operation")
print("1. Addition")
print("2. subtraction")
print("3. multiply")
print("4. divide")

choice=int(input("enter your choice (1-4):"))


   
