# paradigma procedurale (o imperativo)
def presenta(nome,ruolo,azienda):
    return f"{nome} ricopre il ruolo di {ruolo} presso {azienda}"

print(presenta("Luigi","CEO","HoSonnoSrl"))

# paradigma funzionale: currying (serializzazione delle funzioni, costruendo delle pipeline)
def presenta_currying(nome):
    return lambda ruolo: lambda azienda: f"{nome} ricopre il ruolo di {ruolo} presso {azienda}"

print(presenta_currying("Luigi")("CEO")("Stellantis"))

# partial application (parziale compilazione di una funzione)
from functools import partial
presenta_luigi = partial(presenta,"Luigi","Amministratore")
print(presenta_luigi("Apta"))