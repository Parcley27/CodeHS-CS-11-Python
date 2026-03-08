number = int(input("Number: "))

if number < 0:
    print(f"""{number} is negative""")

elif number > 0:
    print(f"""{number} is positive""")

else:
    print("That number is zero")