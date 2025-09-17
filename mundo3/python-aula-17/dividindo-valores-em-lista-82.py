resposta = ""
valores = []
valores_impar = []
valores_pares = []

while resposta != "N":
  valores.append(int(input("Digite um valor: ")))
  resposta = str(input("Deseja continuar? [S/N]")).strip().upper()

for valor in valores:
  if valor % 2 == 0:
    valores_pares.append(valor)
  else:
    valores_impar.append(valor)

print(f"Os valores digitados fora {valores}")
print(f"Os valores digitados que são pares foram {valores_pares}")
print(f"Os valores digitados que são impar foram {valores_impar}")

