def f(c):
    try: 
        farenheit = (int(c) * 1.8) + 32
        return round(farenheit, 3)
    
    except ValueError:
        return "Error: Improper input."

def c(f):
    try:
        celcius = (int(f) - 32) / 1.8
        return round(celcius, 3)
    
    except ValueError:
        return "Error: Improper input."

print(f(input("Celcius: ")))
print(c(input("Farenheit: ")))