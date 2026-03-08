with open("data.txt", 'r') as file:
    numbers = file.readlines()
    
    file.close()

total = sum(int(num.strip()) for num in numbers if num.strip().isdigit())

with open("sum.txt", 'w') as file:
    file.write(str(total))
    
    file.close()

print(f"Sum ({total}) written to {output_file}")