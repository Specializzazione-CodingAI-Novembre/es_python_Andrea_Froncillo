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