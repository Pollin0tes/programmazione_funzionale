
from functools import reduce


film = [
    {"titolo": "Interstellar", "genere": "Sci-Fi", "durata_min": 150, "tema": "fantascienza", "disponibile": True},
    {"titolo": "Ted2", "genere": "commedia", "durata_min": 117, "tema": "commedia", "disponibile": True},
    {"titolo": "Biancaneve", "genere": "cartone animato", "durata_min": 94, "tema": "principesse", "disponibile": False},
    {"titolo": "Inception", "genere": "Sci-Fi", "durata_min": 148, "tema": "fantascienza", "disponibile": True},
    {"titolo": "Man In Black", "genere": "Spionaggio", "durata_min": 156, "tema": "agenti 007", "disponibile": True},
    {"titolo": "Titanic", "genere": "Romantico", "durata_min": 134, "tema": "navi che affondano", "disponibile": True}
]

def filtra_tema(tema):
    return lambda film: film["tema"].lower() == tema.lower()

def filtra_durata_massima(durata_massima):
    return lambda film: film["durata_min"] <= durata_massima

def filtra_parola_chiave(parola_chiave):
    return lambda film: parola_chiave.lower() in film["titolo"].lower()

def solo_disponibili(film):
    return film["disponibile"]

def filtra_film(film_list, *filtri):
    return list(reduce(lambda acc, filtro: filter(filtro, acc), filtri, film_list))

def mostra_film(film_list):
    if not film_list:
        print("Nessun film trovato.")
    else:
        print("\n".join(map(lambda film: f"Titolo: {film['titolo']}, Durata: {film['durata_min']} min, Tema: {film['tema']}", film_list)))
print("Film filtrati per tema 'fantascienza':")
filtri_1 = [filtra_tema("fantascienza"), solo_disponibili]
film_filtrati_1 = filtra_film(film, *filtri_1)
mostra_film(film_filtrati_1)

print("\n" + "="*40 + "\n")

print("Film filtrati per durata massima di 120 minuti, solo disponibili:")
filtri_2 = [filtra_durata_massima(120), solo_disponibili]
film_filtrati_2 = filtra_film(film, *filtri_2)
mostra_film(film_filtrati_2)

print("\n" + "="*40 + "\n")

print("Film filtrati per parola chiave 'Men In Black':")
filtri_3 = [filtra_parola_chiave('Men In Black'), solo_disponibili]
film_filtrati_3 = filtra_film(film, *filtri_3)
mostra_film(film_filtrati_3)