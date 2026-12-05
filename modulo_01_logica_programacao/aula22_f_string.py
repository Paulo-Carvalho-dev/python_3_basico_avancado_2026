"""
Formatação básica de strings
s - string
d - int
f - float
.<número de dígitos>f
x ou X - Hexadecimal
(Caractere)(><^)(quantidade)
> - Esquerda
< - Direita
^ - Centro
= - Força o número a aparecer antes dos zeros
Sinal - + ou -
Ex.: 0>-100,.1f
Conversion flags - !r !s !a __repr__
"""

variavel = ('ABC')
print(f'{variavel}')
print(f'.{variavel:>10}') # Fazendo um peding (preenchendo a esquerda)
print(f'{variavel:<10}.') # Fazendo um peding (preenchendo a direita)
print(f'{variavel:^10}.') # Fazendo um peding (preenchendo centro)
print(f'{variavel:$>10}.') # Fazendo um peding (preenchendo com outro caractere)
print()
print(f'{-1000.556655:.1f}')
print(f'{1000.556655:+.1f}')
print(f'{1000.556655:0>+10.1f}')
print(f'{1000.556655:0=+10.1f}')
print(f'O Hexadecimal de 3544 é {3544:08x}')
print(f'{variavel!r}')
