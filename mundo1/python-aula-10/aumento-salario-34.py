salario = float(input("Digite o seu salário: "))

if salario > 1250:
  aumento = salario*0.10
  novoSalario = salario + aumento
  print("Seu novo salário é: R$ {:.2f}".format(novoSalario))
  print("bleh")

else:
  aumento = salario*0.15
  novoSalario = salario + aumento
  print("Seu novo salário é: R$ {:.2f}".format(novoSalario))
  print("blaaaah")