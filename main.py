import random

numeros = []
pares = []
impares = []
for i in range(6):
    numero = random.randint(1, 100)
    numeros.append(numero)
    
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)
print(numeros)
print(pares)
print(impares)