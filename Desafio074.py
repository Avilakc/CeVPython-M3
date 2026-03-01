'''Crie um programa que vai gerar cinco números aletórios e colocar em uma tupla.
Depois disso, mostre a listagem de números gerados e também 
indique o menor e o maior valor que estão na tupla.'''
from random import randint

tupla = tuple(randint(1,10) for n in range(5))
ma = max(tupla)
mn = min(tupla)

print(f'Os números gerados foram: {tupla}')
print(f'O Maior número foi {ma} e o Menor número foi {mn}')

