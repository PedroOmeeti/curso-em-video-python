import math

cOposto = float(input("Dígite o cateto oposto de um triangulo retângulo: "))
cAdjacente = float(input("Dígite o cateto adjacente de um triangulo retângulo: "))

hipotenusa = math.sqrt(math.pow(cOposto, 2) + math.pow(cAdjacente, 2))

print("\nA Hipotenusa deste triangulo retângulo é de: {:.3f}".format(hipotenusa))

