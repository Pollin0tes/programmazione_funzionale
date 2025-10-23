nomi = ["Luca","Riccardo","Simone","fabio","federico","luigi","ada","ugo"]

# 1° step funzionale: rimozione nomi brevi (<5 lettere) f(x)
risultato_1 = list(filter(lambda nome: len(nome)>4,nomi))
print(risultato_1)

# 2° step funzionale: nomi in maiuscolo g(f(x))
# risultato_2 = map(str.upper, risultato_1)
risultato_2 = map(str.upper, filter(lambda nome: len(nome)>4,nomi))
print(list(risultato_2))

# ottenere h(g(f(x)))

# 3° step funzionale: riordinare in ordine alfabetico h(g(f(x)))
# risultato_3 = map(str.upper, risultato_2)
risultato_3 = sorted(map(str.upper, filter(lambda nome: len(nome)>4,nomi)))
print(list(risultato_3))

# "prova del 9": garantisco immutabilità e purezza della funzione del paradigma funzionale
print(nomi)