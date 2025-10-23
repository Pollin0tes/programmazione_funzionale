def data(giorno):
    return lambda mese: lambda anno: f"{giorno}/{mese}/{anno}"

def data_americana(giorno):
    return lambda mese: lambda anno: f"{mese}/{giorno}/{anno}"
print(data(25)(12)(2004))
print(data_americana(25)(12)(2004))
