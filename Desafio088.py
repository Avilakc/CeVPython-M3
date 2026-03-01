'''Faça um programa que ajuda um jogador da MEGA SENA a criar palpites.
O programa vai perguntas quantos jogos serão gerados e vai sortear 6 números.
Entre 1 a 60 para cadda jogo, cadastrando tudo em uma lista composta.'''

from random import randint
from time import sleep

lista = list()
jogos = list()

print('-'* 30)
print('     MEGA SENA     ')
print('-'* 30)

quant = int(input('Quantos jogos você deseja sortear? '))
tot = 1

while tot <= quant:
    cont = 0
    while True:
        num = randint(1, 60)
        if num not in lista:
            lista.append(num)
            cont += 1
        if cont >= 6:
            break

    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    tot +=1

print('-='*3, f'Sorteando {quant} Jogos', '-='*3)

for i, l in enumerate(jogos):
    print(f'Jogo {i+1}: {l}')
    sleep(1)

print('-='*5, '<BOA SORTE!>', '-='*5)