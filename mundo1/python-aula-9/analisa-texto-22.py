nome = str(input("Digite o seu nome: "))

print(nome.upper())
print(nome.lower())
print("O seu nome possúi {} letras".format(len(nome.replace(' ', ''))))
# print("O seu nome possúi {} letras".format(len(nome) - nome.count(" ")))
print(len(nome.split()[0]))
print(nome.find(" "))