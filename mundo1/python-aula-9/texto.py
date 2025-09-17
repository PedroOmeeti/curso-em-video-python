frase = "Curso em Vídeo Python"

print(frase[0:14:2]) # Croe ie
print(len(frase)) # 21
print(frase.count('o', 0,13)) # 1
print(frase.find('deo')) # começou na posição 11
print(frase.find('Android')) # retorna -1

print('Curso' in frase) # retorna "True"

# ========================================================== #
#Transformação

frase.replace('Python', 'Android') # não funcionou, tem que printar
print(frase.replace('Python', 'Android'))

print(frase.upper())
print(frase.lower())
print(frase.capitalize()) # Só primeiro caractere fica maiusculo
print(frase.title()) # Ele ve quantas palavras tem na frase e deixa todas as palavras com a primeira letra maiuscula
print(frase.strip()) # Ele remove os espaços inúteis 
print(frase.rstrip()) # Ele remove os espaços inúteis // Remove os espaços da direita
print(frase.lstrip()) # Ele remove os espaços inúteis // Remove os espaços da esquerda

# ========================================================== #
#Divisão

print(frase.split()) # Ele vai fazer uma divisão nos locais que tem espaço e transformar em uma nova lista // Recomendação de estudar
# ========================================================== #
# Junção
print('-'.join(frase.split())) # Retorna "Curso-em-Vídeo-Python"
# ========================================================== #
