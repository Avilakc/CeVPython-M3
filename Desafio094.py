''''Crie um programa que leia o nome, sexo e idade de várias pessoas, guardando os dados de cada pessoa em um dicionário e todos os dicionários em uma lista.
No final, mostre:
A) Quantas pessoas foram cadastradas. FEITO
B) A média de idade do grupo. FEITO
C) Uma lista com o nome de todas as mulheres.
D) Uma lista com todas as pessoas com idade acima da média.'''

pessoa = dict()
galera = list()
mulher = list()
m= soma = 0

while True:
    pessoa.clear()
    pessoa['nome'] = str(input('Nome: '))
    while True:
        pessoa['sexo'] = str(input('Sexo: ')).strip().upper()[0]
        if pessoa['sexo'] in 'MF':
            break
        print('ERRO! digite apenas M ou F.')
    pessoa['idade'] = int(input('Idade: '))
    soma +=pessoa['idade']
    if pessoa['sexo'] in 'F':
        mulher.append(pessoa['nome'])
    galera.append(pessoa.copy())
    while True:
        rsp = str(input('Deseja adicionar mais pessoas? [S/N]: ')).strip().upper()[0]
        if rsp in 'SN':
            break
        print('ERRO! Digite apenas S ou N')
    if rsp in 'N':
        break
print('-='*30)
m = soma /len(galera)
print(f'No total, foram cadastradas: {len(galera)} Pessoas!')
print(f'A media do grupo é de: {m:5.2f} Anos')
print(f'As mulheres cadastradas foram: {mulher}')
print(f'As pessoas acima da media de idade são:')
for pessoa in galera:
    if pessoa['idade'] > m:
        print(pessoa)