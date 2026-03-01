''' Aprimore o desafio 093 para que ele funcione com vários jogadores, incluindo um sistema de visualização de detalhes do aproveitamento de cada jogador.'''
time = list()
gols = list()
jogador = dict()

while True:
    jogador.clear()
    jogador['nome'] = str(input('Nome: '))
    jogador['partidas'] = int(input(f'Quantas partidas {jogador["nome"]} jogou? '))
    gols.clear()
    for c in range (jogador['partidas']):
        gols.append(int(input(f'Quantos gols na partida {c+1}: ')))
    jogador['gols'] = gols[:]
    jogador['total'] = sum(gols)
    time.append(jogador.copy())

    while True:
        rsp = str(input('Deseja adicionar mais jogadores? [S/N]: ')).strip().upper()[0]
        if rsp in 'SN':
            break
        print('ERRO! Digite apenas S ou N.')
    if rsp in 'N':
        break
print('-='*30)
print('cod ',end='')
for i in jogador.keys():
    print(f'{i:<8}',end=' ')
print()
print('-'*40)
for k, v in enumerate(time):
    print(f'{k:>2} ',end=' ')
    for d in v.values():
        print(f'{str(d):<8}',end=' ')
    print()
print('-'*40)
while True:
    busca = int(input('Deseja ler os dados de qual jogador? (999 para encerrar): '))
    if busca == 999:
        break
    if busca >= len(time):
        print(f'ERRO! Não há jogador com o código {busca}.')
    else:
        print(f'Levantamento do Jogador: {time[busca]["nome"]}.')
        for i, g in enumerate(time[busca]['gols']):
            print(f'   No Jogo {i+1} teve {g} gols.')
        print('-'*40)
print('Programa Encerrado!')