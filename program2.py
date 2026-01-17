# Program 2: Skriv text till filen

filename = "data.txt"

text = "Hej! Detta är text som skrivs till filen.\nPython är kul!"

with open(filename, "w") as file:
    file.write(text)

print("Text har skrivits till filen.")
