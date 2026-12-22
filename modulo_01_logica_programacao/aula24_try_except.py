"""
Introdução ao try/except
try => tentar executar o código
except => ocorreu algum erro ao tentar executar
"""

# print(123)
# print(456)
# float('a')

numero_str = input('Vou dobrar o número que você digitar: ')


if numero_str.isdigit():
    numero_float = float(numero_str)
    print(f'O número de {numero_str} é {numero_float * 2}')
else:
    print('Isso não é um número.')