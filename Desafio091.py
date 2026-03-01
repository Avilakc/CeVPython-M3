''' Crie um programa onde 4 jogadores joguem um dado e tenham resultados aleatórios.
guarde esses resultados em um dicionário.
No final coloque esse dicionário em ordem, sabendo que o vencedor tirou o maior número no dado.'''

from random import randint
from operator import itemgetter

resultado = dict()

for c in range(1, 5):
    resultado[f'Jogador{c}'] = randint(0, 6)
    print(f'O Jogador{c} tirou {resultado[f"Jogador{c}"]}')

ranking = sorted(resultado.items(), key=itemgetter(1), reverse=True)

print('-'*25)
print(f'{"RANKING DOS JOGADORES":^25}')
print('-'*25)

for i in range(0,4):
    print(f'{i+1} Lugar: {ranking[i][0]} com {ranking[i][1]}')