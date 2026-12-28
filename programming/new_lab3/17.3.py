from random import randint
sp_1 = [randint(-10,10) for i in range(10)]
sp_2= [randint(-10,10) for i in range(10)]
def obshie(x,y):
    x = set(sp_1)
    y = set(sp_2)
    obshak = [eli for eli in y if eli in x]
    return obshak
print(obshie(sp_1,sp_2))
print(sp_1)
print(sp_2)