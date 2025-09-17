from time import sleep


print("=--=" * 6 + "Conversor de bases numéricas" + "=--=" * 6)
escolha = int(input("1 - Binário \n2 - Octal \n3 - Hexadecimal \nEscolha a base de conversão: "))
if escolha == 1: 
  nomeEscolha = "binário"
elif escolha == 2:
  nomeEscolha = "octal"
elif escolha == 3:
  nomeEscolha = "hexadecimal"
else:
  print("xxxxxxxxxxxxxxxxxxxx Número Inválido xxxxxxxxxxxxxxxxxxxx")
  exit()

numero = int(input("\nDigite um número para ser convertido para {}: ".format(nomeEscolha)))
print("\n")
print("=--=" * 10)
print("Calculando...")
print("=--=" * 10)
sleep(2)

if escolha == 1:
  binario = format(numero, "b")
  print("A conversão do número: {} para {} é: {}".format(numero, nomeEscolha, binario))
elif escolha == 2:
  octal = format(numero, "o")
  print("A conversão do número: {} para {} é: {}".format(numero, nomeEscolha, octal))
elif escolha == 3:
  hexadecimal = format(numero, "x")
  print("A conversão do número: {} para {} é: {}".format(numero, nomeEscolha, hexadecimal))
