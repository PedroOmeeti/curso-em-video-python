import math

angulo = int(input("Digite um ângulo: "))
radians = math.radians(angulo)
seno = math.sin(radians)
cosseno = math.cos(radians)
tangente = math.tan(radians)

print("O angulo é: {} \nO seu seno é: {:.2f}\nO seu cosseno é: {:.2f}\nA sua tangente é: {:.2f}".format(angulo, seno, cosseno, tangente))