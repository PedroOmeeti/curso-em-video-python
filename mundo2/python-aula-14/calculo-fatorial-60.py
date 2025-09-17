numeroFatorial = int(input("Digite um número para saber o seu fatorial: "))
contador = numeroFatorial
fatorial = 1
print("\033[31m{}! = ".format(numeroFatorial), end = "")
while contador >= 1:
  fatorial = numeroFatorial * fatorial
  if numeroFatorial == 1:
    print("{} = {}".format(numeroFatorial,fatorial), end = "")
  else: 
    print("{}x".format(numeroFatorial), end = "")
  if numeroFatorial > 0:
    numeroFatorial = numeroFatorial - 1
  contador = contador - 1

print("\nO fatorial é: {}".format(fatorial))
