# Program 3: Läs från fil och skriv till stdout

filename = "data.txt"

with open(filename, "r") as file:
    content = file.read()

print("Innehåll i filen:")
print(content)
