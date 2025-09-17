# numero = str(input("Digite uma sequência de 4 números: "))

# print("Unidade: {}".format(numero[3]))
# print("Dezena: {}".format(numero[2]))
# print("Centena: {}".format(numero[1]))
# print("Milhar: {}".format(numero[0]))

## maneira matematica mais funcional matematicamente correta importante brutal wow

n = int(input("Digite um número: "))
u = n // 1 % 10
d = n // 10 % 10
c = n // 100 % 10
m = n // 1000 % 10
print("Unidade: {}".format(u))
print("Dezena: {}".format(d))
print("Centena: {}".format(c))
print("Milhar: {}".format(m))