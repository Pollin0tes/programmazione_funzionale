# procedurale
def area_rettangolo(base,altezza):
    return base * altezza

def area_triangolo(base,altezza):
    return base * altezza * 0.5

def perimetro_rettangolo(base,altezza):
    return (base+altezza)*2

print(area_rettangolo(10,20))
print(area_triangolo(10,20))

# currying
def area_currying(base):
    return lambda altezza: base * altezza

print(area_currying(10)(20))