def add(num1, num2):
    print(f"""{num1} + {num2} = {num1 + num2}""")

def subtract(num1, num2):
    print(f"""{num1} - {num2} = {num1 - num2}""")

def multiply(num1, num2):
    print(f"""{num1} * {num2} = {num1 * num2}""")

num1 = int(input("First number: "))
num2 = int(input("Second number: "))

operation = input("Choose an operation (add, subtract, multiply): ")

if operation == "add":
    add(num1, num2)

elif operation == "subtract":
    subtract(num1, num2)

elif operation == "multiply":
    multiply(num1, num2)

else:
    print("Invalid operation")