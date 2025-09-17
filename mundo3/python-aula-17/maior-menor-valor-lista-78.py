valor = []

for i in range(0, 5):
  valor.append(int(input("Digite um valor: ")))

print(f"O maior valor foi {max(valor)} e o menor valor foi o {min(valor)}")
print("=--=" * 10)
print(f"O maior valor estava nas posições:", end=" ")
for pos, numero in enumerate(valor):
  if numero == max(valor):
    print(pos+1, end=" ")
  
print(f"\ne o menor estava nas posições:", end=" ")
for pos, numero in enumerate(valor):
  if numero == min(valor):
    print(pos+1, end=" ")