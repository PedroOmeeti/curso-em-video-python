teste = []
teste.append("Pedro")
teste.append(20)
galera = []
galera.append(teste[:])
teste[0] = "Beatriz"
teste[1] = 19
galera.append(teste[:])
print(galera)

galera = []
dados = []

for i in range(0,3):
  dados.append(str(input("Nome: ")))
  dados.append(int(input("Idade: ")))
  galera.append(dados[:])
  dados.clear()

for pessoa in galera:
  if pessoa[1] >= 18:
    print(f"{pessoa[0]} é maior de idade.")
  else:
    print(f"{pessoa[0]} é menor de idade.")