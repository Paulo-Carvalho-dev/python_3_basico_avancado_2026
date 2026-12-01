# Operador lógico in e not in
# Strings são iteráveis
# 0 1 2 3 4
# P a u l o
#-5-4-3-2-1

# nome = 'Paulo'
# print(nome[2])
# print(nome[-4])
# print('Pau' in nome)
# print('oi' in nome)
# print(10 * '=-')
# print('lo' not in nome)
# print('oi' not in nome)

nome = input('Digite seu nome: ')
procurar = input('Digite o que voce deseja encontrar: ')


if procurar in nome:
    print(f'{procurar} esta em {nome}')
else:
    print(f'{procurar} não está em {nome}')
