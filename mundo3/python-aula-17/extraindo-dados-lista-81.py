lista_valores = []
resposta = ""
while resposta != "N":
  valor = int(input("Digite um valor: "))
  lista_valores.append(valor)

  resposta = str(input("Deseja continuar? [S/N]")).strip().upper() 

print(f"A quantidade total de números digitados é de {len(lista_valores)} números")
lista_valores.sort(reverse=True)
print(f"A lista ordenada em ordem descrescente é {lista_valores}")

print("O NÚMERO 5 FOI ENCONTRADO NA LISTA" if 5 in lista_valores else "O NÚMERO 5 NÃO FOI ENCONTRADO NA LISTA")