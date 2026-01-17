filename = "keylogger.txt"

print("Skriv text. Skriv 'exit' för att avsluta.")

with open(filename, "a", encoding="utf-8") as file:
    while True:
        text = input("> ")
        if text.lower() == "exit":
            print("Avslutar programmet.")
            break

        file.write(text + "\n")
