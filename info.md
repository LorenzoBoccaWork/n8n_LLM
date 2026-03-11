## Obiettivo del modulo
Imparare le basi di Python per poter leggere, trasformare e salvare dati, applicabili all'automazione dei workflow (es. in n8n).  
Alla fine del modulo sarai in grado di:
- Creare e usare ambienti virtuali
- Scrivere piccoli script Python
- Gestire dati strutturati (JSON e CSV)
- Applicare filtri e trasformazioni sui dati
- Integrare Python nei workflow di automazione

---

## 1. Installazione e setup su Ubuntu

### Verificare Python
Apri il terminale e scrivi:
```

python3 --version

```
Se non installato:
```

sudo apt update
sudo apt install python3

```

### Installare pip
Controlla se pip è presente:
```

pip3 --version

```
Se non installato:
```

sudo apt install python3-pip

```

### Installare venv
```

sudo apt install python3-venv

```

---

## 2. Creare cartella progetto
```

mkdir python-automation
cd python-automation

```

---

## 3. Creare e attivare l'ambiente virtuale
```

python3 -m venv venv
source venv/bin/activate

```
Vedrai nel terminale: `(venv)`  

**Per uscire dall'ambiente virtuale:**
```

deactivate

```

---

## 4. Struttura consigliata del progetto
```

python-automation/
│
├── venv/             # ambiente virtuale (non modificare)
├── script.py         # tuoi script Python
├── dati.json         # file dati JSON
├── dati.csv          # file dati CSV
└── trasformazione.py # script per elaborazioni dati

````

---

## 5. Concetti base di Python

### Variabili e tipi di dato
```python
nome = "Marco"    # stringa
eta = 25          # intero
attivo = True     # booleano
````

### Liste

```python
numeri = [1,2,3,4]
nomi = ["Anna","Luca","Marco"]
```

### Dizionari

```python
persona = {"nome": "Anna", "eta": 30, "citta": "Milano"}
print(persona["nome"])  # output: Anna
```

### Controllo del flusso

```python
# If / Else
if eta >= 18:
    print("Maggiorenne")
else:
    print("Minorenne")

# Ciclo for
for n in numeri:
    print(n)

# Ciclo while
i = 0
while i < 5:
    print(i)
    i += 1
```

### Funzioni

```python
def saluta(nome):
    print("Ciao", nome)

saluta("Marco")
```

---

## 6. Lettura e scrittura file

### Leggere CSV

```python
import csv

with open("dati.csv") as file:
    reader = csv.reader(file)
    for riga in reader:
        print(riga)
```

### Leggere JSON

```python
import json

with open("dati.json") as file:
    dati = json.load(file)

print(dati)
```

### Scrivere JSON

```python
import json

dati = {"nome": "Anna", "eta": 25}

with open("output.json", "w") as file:
    json.dump(dati, file)
```

---

## 7. Trasformazioni dati

Esempio: filtrare persone maggiorenni da JSON

```python
maggiorenni = []

for p in dati:
    if p["eta"] >= 18:
        maggiorenni.append(p)

print(maggiorenni)
```

---

## 8. Consiglio pratico per workflow di automazione

Esempio di processo tipico:

```
API → JSON → Python script → filtro/trasformazione → CSV → automazione in n8n
```

* Python permette di fare trasformazioni complesse che in n8n sarebbero difficili solo con nodi grafici.
* Usare ambienti virtuali evita conflitti tra librerie nei vari progetti.

---

## 9. Comandi rapidi

| Azione                   | Comando                    |
| ------------------------ | -------------------------- |
| Attivare venv            | `source venv/bin/activate` |
| Uscire da venv           | `deactivate`               |
| Controllare Python       | `python3 --version`        |
| Controllare pip          | `pip3 --version`           |
| Creare ambiente virtuale | `python3 -m venv venv`     |
| Eseguire script          | `python3 script.py`        |

```

