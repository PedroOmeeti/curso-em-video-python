continuar = ''
n = 0
listaNumeros = []
media = 0

while continuar != "N":
  n = int(input("Digite um número: "))
  listaNumeros.append(n)
  continuar = str(input("Você deseja continuar? [S/N]: "))

media = sum(listaNumeros) / len(listaNumeros)
listaNumeros = sorted(listaNumeros)
menor = listaNumeros[0]
maior = listaNumeros[len(listaNumeros)-1]
print("A média entre todos os valores é de {}".format(media))
print("O maior número foi {}, e o menor número foi {}".format(maior,menor))