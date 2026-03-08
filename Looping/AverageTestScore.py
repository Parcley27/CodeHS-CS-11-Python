totalTestScore = 0

for testNumber in range(1, 4):
    totalTestScore += int(input(f"""Test #{testNumber}: """))

print(f"""Average Score: {round(totalTestScore / 3, 2)}""")