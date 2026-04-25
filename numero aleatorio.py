import random

numero = random.randint(1, 100)
intento = 0
while intento != numero:
    intento = int(input("Ingrese un numero(1-100): "))

    if intento < numero:
        print("muy bajo")
    elif intento > numero:
        print("muy alto")
    else:
        print("correcto")
