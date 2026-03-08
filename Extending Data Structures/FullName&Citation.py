first = input("First name: ")
second = input("Second name: ")

print(f"""Full name: {first} {second}""")

first, second = second, first

print(f"""Citation: {first}, {second}""")