numeros_por_extenso = ("zero", "um", "dois", "três", "quatro", "cinco", "seis","sete", "oito", "nove", "dez", "onze", "doze", "treze","quatorze", "quinze", "dezesseis", "dezessete", "dezoito", "dezenove", "vinte")
numero = int(input("Digite um número de 0 a 20: ")) 
while numero < 0 or numero > 20:
  numero = int(input("Digite um número de 0 a 20: ")) 

print(f"O número escolhido foi o {numero} e ele escrito por extenso é {numeros_por_extenso[numero]}")