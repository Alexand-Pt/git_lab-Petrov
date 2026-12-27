
formyla = [('H', 2), ('Al', 6),('B',3)]

def f(x):
    tablica = {"H":1.008, "He": 4.0026, "B":10.81, 'Al': 26.9815, 'Li':6.94}
    summ = 0
    for eli, ind in formyla:
        summ = summ+ tablica[eli]* ind
    return summ
print(round(f(formyla),2))