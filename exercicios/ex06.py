"""
Faça um programa que peça ao usuário para digitar um número inteiro,
informe se este número é par ou ímpar. Caso o usuário não digite um número
inteiro, informe que não é um número inteiro.
"""

numero = input('Digite um numero inteiro: ')

if numero.isdigit():
    numero_int = int(numero)
    if numero_int % 2 == 0:
        print(f'Número {numero_int} é PAR!')
    else:
        print(f'Número {numero_int} é IMPAR!')
else:
    print('Voce não digitou um número inteiro.')
    