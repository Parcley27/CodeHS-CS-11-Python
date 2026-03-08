def sunny():
    print("Wear Sandals")

def rainy():
    print("Wair Galoshes")
    
def snowy():
    print("Wear Boots")

weather = input("What is the weather? (sunny, rainy, snowy): ")

if weather == "sunny":
    sunny()

elif weather == "rainy":
    rainy()

elif weather == "snowy":
    snowy()

else:
    print("Provided weather option unknown")