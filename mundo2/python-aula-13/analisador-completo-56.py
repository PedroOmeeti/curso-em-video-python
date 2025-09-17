nomes = []
idadesGrupo = []
idadeHomemVelho = 0
idade = 0
qtdMulheres = 0
contador = 0

for i in range(1,5):
 print("----- {}ª PESSOA -----".format(i))
 nome = str(input("Nome: "))
 nomes.append(nome)
 sexo = str(input("Sexo [M/F]: ")) 
 
 if sexo in "Mm":
  idade = int(input("Idade: "))
  if idade > idadeHomemVelho:
    idadeHomemVelho = idade
    indicePessoa = i-1
 if sexo in "Ff": 
  idade = int(input("Idade: "))
  qtdMulheres = qtdMulheres + 1
  if idade < 20:
   contador = contador + 1
 idadesGrupo.append(idade)

print("A Média de idade do grupo é de: {:.0f}".format(sum(idadesGrupo) / len(idadesGrupo)))
print("O homem mais velho é o {}, e ele tem {} anos".format(nomes[indicePessoa], idadeHomemVelho))
print("Das {} mulheres, {} tem menos de 20 anos.".format(qtdMulheres, contador))