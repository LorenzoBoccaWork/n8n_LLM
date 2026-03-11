import csv

# Apriamo il file CSV
with open("dati.csv", mode="r", encoding="utf-8") as file:
    
    reader = csv.DictReader(file)

    print("Tutti i dati nel file CSV:\n")

    for riga in reader:
        nome = riga["nome"]
        eta = int(riga["eta"])
        citta = riga["citta"]
        email = riga["email"]

        print(f"Nome: {nome} | Età: {eta} | Città: {citta} | Email: {email}")

print("\nPersone maggiorenni:\n")

# Riapriamo il file per filtrare i maggiorenni
with open("dati.csv", mode="r", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for riga in reader:
        eta = int(riga["eta"])

        if eta >= 18:
            print(riga["nome"])