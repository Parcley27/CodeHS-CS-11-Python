"""
age = int(input("Age: "))

bornInUS = True if input("Born in the US? (y/n) ") == "y" else False

yearsOfUSResidency = int(input("Years of US residency: "))

if age >= 35 and bornInUS and yearsOfUSResidency >= 14:
    print("You are eligible to run for president!")

else:
    print("You are not eligible to run for president.")

if age < 30:
        print("You are too young. You must be at least 35 years old.")
    
if not bornInUS:
    print("You must be born in the US.")

if yearsOfUSResidency < 14:
    print("You have not been a resident for long enough.")

"""


Age = int(input("Age: "))
BornLocation = str(input("Born in the U.S.?(Yes/No): "))
Year = input("Years of Residency: ")

if((Age>=35) and (BornLocation=="Yes") and (Year>=14)):
    print("You are eligible to run for president!")
else:
    print("You are not eligible to run for president.")
if(Age<35):
    print("You are too young. You must be at least 35 years old.")
if(BornLocation=="No"):
    print("You must be born in the U.S. to run for president.")
if(Year<14):
    print("You have not been a resident for long enough.")