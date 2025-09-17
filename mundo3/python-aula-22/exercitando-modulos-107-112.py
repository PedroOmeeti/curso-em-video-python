from metodos import moeda
from metodos import dados

p = dados.leiaDinheiro("Digite o preço: R$")
moeda.resumo(p, 80, 35)





#107 - 109
# print(f"A metade de {moeda.moeda(p)} é {moeda.metade(p, True)}")
# print(f"O dobro de {moeda.moeda(p)} é {moeda.dobro(p, True)}")
# print(f"Aumentando 10%, temos {moeda.aumentar(p, True)}")
# print(f"Reduzindo 13%, temos {moeda.diminuir(p, True)}")