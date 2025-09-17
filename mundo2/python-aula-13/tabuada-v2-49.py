print("=--=" * 5 + "TABUADA V2" + "=--=" * 5)

escolhaTabuada = int(input("Digite o número de qual tabuada você quer saber: "))

for i in range(1,11):
  print(str(escolhaTabuada) + "x" + str(i) + "= " + str(escolhaTabuada*i))