'''Crie um programa que tenha uma função chamada voto() que vai receber como parâmetro o ano de nascimento de uma pessoa,
retortnando um valor literal indicando se uma pessoa tem o voto NEGADO, OPCIONAL OU OBRIGRATÓRIO nas eleições.

Voto obrígatorio entre 18 a 70
16 e 17 anos: Opcional
Abaixo de 16: Negado
'''
'''def voto():

    print('-'*35)
    a = int(input('Em que ano você nasceu? '))
    i = 2026 - a
    v = str
    if i >= 18:
        v = 'OBRÍGATORIO'
    if i < 16:
        v = 'NEGADO'
    if i > 70 or i == 16 or i == 17:
        v = 'OPCIONAL'
    print('-'*35)
    print(f'Com {i} anos o voto é: {v}')
    print('-'*35)

voto()'''

def voto():
    from datetime import date
    print('-'*35)
    a = int(input('Em que ano você nasceu? '))
    i = date.today().year - a
    if i < 16:
        return f'Com {i} anos: VOTO NEGADO'
    elif i > 70 or i == 16 or i == 17:
        return f'Com {i} anos: VOTO OPCIONAL'
    else:
        return f'Com {i} anos: VOTO OBRÍGATORIO'


print(voto())