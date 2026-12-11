"""
Fatiamento de strings
 012345678
 Olá mundo
-987654321
Fatiamento [i:f:p] [::]
Obs.: a função len retorna a qtd 
de caracteres da str
"""
variavel = 'Olá mundo'
print(variavel[4:8]) # Gerealmente em Python o indice final Não é incluido
print(variavel[4:]) # final da string
print(variavel[0:5]) # começo da string
print(variavel[:5]) # Se omitir o inicio o Python sabe que é pra pegar do começo
print(variavel[-8:-2]) # indices negativos

# len retorna a quantidade dos caracteres
# Utilizada para checar o tamanho
print(len(variavel))

# Passo "p"
print(variavel[0:9:2]) # pegando de 2 em 2
print(variavel[::-1]) # inverte a string
print(variavel[-1:-10:-1]) # inverte a string
