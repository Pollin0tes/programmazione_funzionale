# from functools import partial

# def somma(a,b,c):
#     return a+b+c

# somma22e13 = partial(somma,22,13)

# print(somma22e13(10))
    
def somma(a):
    return lambda b: lambda c: a + b + c 
    # sintassi del return: "tante lambda" quanti sono i parametri della funzione che andiamo a serializzare

somma22e13 = somma(22)(13)

sommaTotale = somma22e13(10)
# i passaggi sono i seguenti per costruire il currying
# sommaTotale = somma22e13(10) 
# ma somma22e13(10) = somma(22)(13)
# quindi 
# sommaTotale = somma(22)(13)(10)

print(sommaTotale)

# in un'unica espressione
print(somma(22)(13)(10))
