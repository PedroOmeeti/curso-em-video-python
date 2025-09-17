print("=--=" * 6 + "Calculador de IMC" + "=--=" * 6)
peso = float(input("Digite o seu peso: "))
altura = float(input("Digite a sua altura: "))

# peso dividido por altura ao quadrado
imc = peso / (altura ** 2)
if imc < 18.5:
  print("O seu imc é de {:.1f}. Você está abaixo do peso.".format(imc))
elif imc >= 18.5 and imc < 25:
  print("O seu imc é de {:.1f}. Você está no peso ideal.".format(imc))
elif imc >= 25 and imc < 30:
  print("O seu imc é de {:.1f}. Você está com sobrepeso.".format(imc))
elif imc >= 30 and imc <= 40:
  print("O seu imc é de {:.1f}. Você está obeso.".format(imc))
else:
  print("O seu imc é de {:.1f}. Você está obeso GORDO BALOFO IMENSO.".format(imc))
