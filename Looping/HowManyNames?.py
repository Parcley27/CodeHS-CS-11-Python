nameCount = int(input("How many names do you have?\n(First + Middle + Last)\n"))

userName = ""

for name in range(nameCount):
    userName += input(f"""What is name number {name + 1}? """)
    
    if name != nameCount:
        userName += " "

print("Your name is: " + userName)