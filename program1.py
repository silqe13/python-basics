# Program 1: Skapa en tom fil

filename = "data.txt"

with open(filename, "w") as file:
    pass  # Skapar filen men skriver inget

print(f"Filen '{filename}' har skapats.")
