'''Crie uma tupla preenchida com os 20 primeiros colocados da tabela do campeonato Brasileiro de Futebol, na ordem de colocação. Depois mostre:
 A) Apenas os 5 primeiros colocados.
 B) Os últimos 4 colocados.
 C) Uma lista com os times em ordem alfabética.
 D) Em que posição na tabela está o time da chapecoense.  ''' 

times = ('Bragantino', 'Palmeiras','Chapecoense','Mirassol','Fluminense',
'Bahia','São Paulo','Botafogo','Grêmio','Athletico-PR',
'Coritiba','EC Vitória','Flamengo','Atlético-MG','Vasco da Gama',
'Internacional','Santos','Remo','Corinthians','Cruzeiro')


print('='*40)
print('LISTA DOS TIMES DO BRASILEIRÃO')
print('='*40)
print(f'Os 5 primeiros colocados são: {times[:5]}')
print('='*40)
print(f'Os 4 últimos colocados são: {times[-4:]}')
print('='*40)
print(sorted(times))
print('='*40)
print(f'O Chapecoense está na classificação: {times.index('Chapecoense')+1} ')
print('='*40)