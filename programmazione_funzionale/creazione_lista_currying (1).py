def crea_lista(a):
    return lambda b: lambda c: lambda d: [a,b,c,d]

print(crea_lista(1)(2)(3)(4))