import math

numero = int(input("Digite um número: "))
dobro = numero * 2
triplo = numero * 3
# raiz = math.sqrt(numero)
raiz = numero ** (1/2) # ** indica potência

print("O seu número é: {} O dobro do seu número é: {} O triplo do seu número é: {} A raiz quadrada do seu número é: {:.2f}".format(numero, dobro, triplo, raiz))