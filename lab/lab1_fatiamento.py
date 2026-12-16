# Fatiamento em Python
# pegaremos a string por pedaços
# podendo escolher onde começar e onde terminar
# de quanto em quanto.

variavel = 'Estou aprendendo Python!'
lista_numeros = [1, 2, 3, 5, 6, 7, 8, 9, 10]

# Fatiamento [inicio:fim:passo]

print(variavel[0])

# quando falamos de indice final no fatiamento
# ele não é incluido
print(variavel[:5])
print(variavel[0:5])
print(variavel[6:])
print(variavel[5], 'espaço em branco.')

# Função len() contador de caractere
print(len(variavel), 'caractere, tamaho da string')

# Sintaxe completo do fatiamento em Python
forma_sintaxe = variavel[0:len(variavel):1]
forma_sintaxe_2 = variavel[0:23:1]
print(len(variavel) == 24)
print(forma_sintaxe)
print(forma_sintaxe_2)

# Utilizando o passo no fatiamento, de
# quanto e quando sera pego os valoress
print(variavel[:len(variavel):2])
print(variavel[:len(variavel):3])

# Numeros negativos
print(variavel[::-1])
print(variavel[-1:-25:-1])
print(lista_numeros[::-1])
print(lista_numeros[-1:-25:-1])