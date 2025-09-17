from random import randint

an = randint(0, 6)
tentativa = int(input("Digite um número de 1 a 5: "))

print("Acertou" if tentativa == an else "Errou")
