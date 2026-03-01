'''Crie um programa que leia nome, ano de nascimento e carteira de trabalho e cadastre-sos(com idade)
em um dicionário se por acaso a CTPS for diferente de ZERO, o dicionário receberá também o ano de contratação e o salário.''' 
#Calcule e acrescente, além da idade com quantos anos a pessoa vai se aposentar'''
# Considerando 35 anos para se aposentar.

from datetime import datetime
#datetime.now()

trab = dict()
# contratação + 35 - nascimento

trab['nome'] = str(input('Nome: '))
trab['nascimento'] = int(input('Ano de Nascimento: '))
trab['CTPS'] = int(input('Carteira de Trabalho (0 não tem):'))
if trab['CTPS'] >= 1:
    trab['contratação'] = int(input('Ano de contratação: '))
    trab['salario'] = float(input('Salário: R$'))
    print('='*30)
    print(f'Nome tem valor: {trab["nome"]}')
    print(f'Idade tem o valor: {2026 - trab["nascimento"]}')
    print(f'CTPS tem o valor: {trab["CTPS"]}')
    print(f'Contratação tem o valor: {trab["contratação"]}')
    print(f'Sálario tem o valor: {trab["salario"]}')
    print(f'Aposentadoria tem o valor: {trab["contratação"] + 35 - trab["nascimento"]}')
    print('='*30)
else:    
    print('='*30) 
    print(f'O nome tem valor {trab['nome']}')
    print(f'Idade tem o valor {2026 - trab['nascimento']}')
    print(f'CTPS tem o valor {trab['CTPS']}')
    print('='*30)