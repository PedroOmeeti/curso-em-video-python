frase = str(input("Digite uma frase: ")).strip().upper()

if ''.join(frase.split()) == ''.join(frase[len(frase)::-1].split()):
  print("Esta frase é um palindromo")
else:
  print("Esta frase não é um palindromo")

# print(frase[len(frase)::-1])