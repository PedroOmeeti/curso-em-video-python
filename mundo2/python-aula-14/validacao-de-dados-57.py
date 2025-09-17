sexo = str(input("Digite o seu sexo [M/F]: ")).strip().upper()[0]
while sexo != "M" and sexo != "F":
  sexo = str(input(("Dados inválidos. Digite o seu sexo [M/F]: ")))
print("Cadastrado com sucesso")