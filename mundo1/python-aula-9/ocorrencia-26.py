frase = str(input("Digite uma frase: ")).strip().upper()
print("A letra 'A' apareceu: {} vezes".format(frase.count("A")))
print("A primeira ocorrência foi: {}".format(frase.find("A")+1))
print("A última ocorrência foi: {}".format(frase.rfind("A")+1))