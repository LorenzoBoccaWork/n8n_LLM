import json

with open("dati.json") as file:
    dati = json.load(file)

for persona in dati:
    print(persona["nome"])