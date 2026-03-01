'''Crie um programa que gerencie o aproveitamento de um jogador de futebol.
O programa vai ler o nome do jogador e quantas partidas ele jogou. Depois vai ler a quantidade de gols feitos em cada partida.
No final, tudo isso será guardado em um dicionário, incluindo o total de gols feitos durante o campeonato'''

'''
for i, g in enumerate(ap['gols']):
    print(f'Na Partida {i+1} teve um total de: {g} Gols')

'''
ap = dict()
gols = list()

ap['nome'] = str(input('Nome do Jogador: '))
ap['partidas'] = int(input(f'Quantas partidas {ap["nome"]} jogou? '))

for c in range(ap['partidas']):
    gols.append(int(input(f'Quantos gols na partida {c+1}? ')))

ap['gols'] = gols
ap['total'] = sum(gols)

print('-='*35)
print(ap)

print('-='*35)

print(f'Nome do Jogador: {ap['nome']}')
print(f'Gols realizados: {ap["gols"]}')
print(f'Total de gols: {ap["total"]}')

print('-='*35)

for i in range(ap['partidas']):
    print(f'Na Partida {i+1} teve um total de: {ap["gols"][i]} Gols')
print(f'O Total de gols das {ap["partidas"]} Partidas foi de : {ap["total"]}')