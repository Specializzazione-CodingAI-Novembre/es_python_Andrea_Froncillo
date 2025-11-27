# Scrivere un programma che stampi in console tutti i numeri da uno a cento. 
# Se il numero è multiplo di 3 stampare “PYTHON” al posto del numero; 
# se multiplo di 5 stampare “AI”; 
# se multiplo di 3 e 5 contemporaneamente deve stampare “CODING-AI".

for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print("CODING-AI")
    elif i % 3 == 0:
        print("PYTHON")
    elif i % 5 == 0:
        print("AI")
    else:
        print(i)


# Dato una lista di numeri a scelta, 
# scrivere un programma che calcoli 
# la media solo dei numeri pari contenuti all’interno della lista 


numbers = [1,2,3,4,5,6,7,8,9,10]

pari = [n for n in numbers if n % 2 == 0]

if pari:
    media = sum(pari) / len(pari)
    print(f"La media dei numeri pari è {media}")


# Data una lista contenente una serie di dizionari di utenti con nome, cognome e genere, 
# per ogni utente stampare “Buongiorno Sig. Nome Cognome”  
# o “Buongiorno Sig.ra Nome Cognome” 
# o “Buongiorno Nome Cognome” a seconda del genere

utenti = [
    {"nome": "Luca", "cognome": "Rossi", "genere": "M"},
    {"nome": "Maria", "cognome": "Bianchi", "genere": "F"},
    {"nome": "Alex", "cognome": "Verdi", "genere": "X"}
]

for utente in utenti:
    if utente["genere"] == "M":
        print(f"Buongiorno Sig. {utente['nome']} {utente['cognome']}")
    elif utente["genere"] == "F":
        print(f"Buongiorno Sig.ra {utente['nome']} {utente['cognome']}")
    else:
        print(f"Buongiorno {utente['nome']} {utente['cognome']}")


# Scrivi un programma che:
# chiede all’utente una frase (usare il metodo input());
# conta quante parole contiene;
# individua la parola più lunga;
# mostra la frase in maiuscolo.

message = input("Scrivimi un aforisma \n")

splitted = message.split()
count = len(splitted)
print(f"La frase che hai scritto contiene {count} parole")

long = max(splitted, key=len)
print(f"La parola più lunga della frase è {long}")


upper = message.upper()
print(f"La frase in maiuscolo è {upper}")


# Scrivi un programma che:
# chiede tre numeri all’utente;
# li ordina dal più piccolo al più grande;
# indica quanti di essi sono pari e quanti dispari;

numbers = input("Dammi tre numeri da giocare alla lotteria (separati da spazio)\n")
numeri_splitted = numbers.split()
lista_numbers = [int(n) for n in numeri_splitted]
numeri_ordinati = sorted(lista_numbers)
print(numeri_ordinati)

pari = sum(1 for n in lista_numbers if n % 2 == 0)
dispari = len(lista_numbers) - pari

print(f"I numeri pari sono {pari}")
print(f"I numeri dispari sono {dispari}")



# Scrivi un programma che:
# crea una lista vuota chiamata ordini;
# permette all’utente di aggiungere prodotti finché non inserisce “stop”;
# alla fine stampa: numero totale di prodotti, prima voce, ultima voce.

ordini = []

while True:
    prodotto = input("Inserisci un prodotto (scrivi 'stop' quando hai finito): \n")
    if prodotto.lower() == "stop":
        break
    ordini.append(prodotto)
print(f"Il numerto totale dei prodotti è: {len(ordini)}")

if len(ordini) > 0:
    print(f"Il primo prodotto inserito è stato: {ordini[0]}")
    print(f"L'ultimo prodotto inserito è stato: {ordini[-1]}")