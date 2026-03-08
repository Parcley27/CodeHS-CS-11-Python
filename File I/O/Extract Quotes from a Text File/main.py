file = open("quotes.txt", "r")

line = file.readline()

while line:
    quote = line.split(" - ")[0].strip().strip('"')
    print(quote)
    line = file.readline()

file.close()