prodotti= [
{"nome": "orecchini", "categoria": "gioielli", "prezzo":50, "disponibile": True},
{"nome": "anelli", "categoria": "gioielli", "prezzo":30, "disponibile": True},
{"nome": "piercing", "categoria": "piercing", "prezzo":40, "disponibile": True},
{"nome": "bracciali", "categoria": "bracciali", "prezzo":80, "disponibile": True}
]

def filtra_categoria(categoria):
    return lambda prodotto: prodotto["categoria"] == categoria

def filtra_prezzo_massimo(prezzo_massimo):
    return lambda prodotto: prodotto["prezzo"] <= prezzo_massimo

def filtra_parola_chiave(parola_chiave):
    return lambda prodotto: parola_chiave in prodotto["nome"]
def solo_disponibili(prodotto):
    return prodotto["disponibile"]

def filtra_prodotti(prodotti, *filtri):
    for filtro in filtri:
        prodotti = filter(filtro, prodotti)
    return list(prodotti)

def mostra_prodotti(prodotti):
    if not prodotti:
        print("Nessun prodotto trovato.")
        return
    for prodotto in prodotti:
        print(f"Nome: {prodotto['nome']}, Categoria: {prodotto['categoria']}, Prezzo: {prodotto['prezzo']}, Disponibile: {prodotto['disponibile']}")

prodotti = [
    {"nome": "orecchini", "categoria": "gioielli", "prezzo": 50, "disponibile": True},
    {"nome": "anelli", "categoria": "gioielli", "prezzo": 30, "disponibile": True},
    {"nome": "piercing", "categoria": "piercing", "prezzo": 40, "disponibile": True},
    {"nome": "bracciali", "categoria": "bracciali", "prezzo": 80, "disponibile": True}
]

print("Prodotti filtrati per categoria 'gioielli':")
filtri_1 = [filtra_categoria("gioielli"), solo_disponibili]
prodotti_filtrati_1 = filtra_prodotti(prodotti, *filtri_1)
mostra_prodotti(prodotti_filtrati_1)

print("Prodotti filtrati per categoria 'gioielli':")
filtri_1 = [filtra_categoria("gioielli"), solo_disponibili]
prodotti_filtrati_1 = filtra_prodotti(prodotti, *filtri_1)
mostra_prodotti(prodotti_filtrati_1)

print("\n" + "="*40 + "\n")

print("Prodotti filtrati per prezzo massimo (60€), solo disponibili:")
filtri_2 = [filtra_prezzo_massimo(60), solo_disponibili]
prodotti_filtrati_2 = filtra_prodotti(prodotti, *filtri_2)
mostra_prodotti(prodotti_filtrati_2)

print("\n" + "="*40 + "\n")

print("Prodotti filtrati per parola chiave 'anelli':")
filtri_3 = [filtra_parola_chiave("anelli"), solo_disponibili]
prodotti_filtrati_3 = filtra_prodotti(prodotti, *filtri_3)
mostra_prodotti(prodotti_filtrati_3)