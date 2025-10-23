# 1. Lista di studenti
studenti = [
    {"nome": "Anna Rossi", "classe": "3A", "media": 8.2, "partecipa_volontariato": True, "indirizzo": "Scientifico"},
    {"nome": "Marco Bianchi", "classe": "4B", "media": 7.4, "partecipa_volontariato": False, "indirizzo": "Classico"},
    {"nome": "Luca Verdi", "classe": "3A", "media": 7.8, "partecipa_volontariato": True, "indirizzo": "Tecnico"},
    {"nome": "Giulia Neri", "classe": "5C", "media": 9.1, "partecipa_volontariato": True, "indirizzo": "Scientifico"},
    {"nome": "Sara Blu", "classe": "4B", "media": 6.9, "partecipa_volontariato": False, "indirizzo": "Artistico"},
]

def filtro_per_classe(classe):
    return lambda s: s["classe"] == classe

def filtro_per_media_minima(min_media):
    return lambda s: s["media"] >= min_media

def filtro_per_volontariato(partecipa=True):
    return lambda s: s["partecipa_volontariato"] == partecipa

def filtro_per_nome(parola_chiave):
    return lambda s: parola_chiave.lower() in s["nome"].lower()


filtro = filtro_per_classe("3A")
studenti_filtrati = list(filter(filtro, studenti))


filtro_combinato = lambda s: filtro_per_classe("3A")(s) and filtro_per_media_minima(7.5)(s)
studenti_filtrati_finale = list(filter(filtro_combinato, studenti))

print("Studenti filtrati:")
print(*studenti_filtrati_finale, sep="\n")