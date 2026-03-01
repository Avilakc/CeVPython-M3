''' Faça um programa que tenha uma função notas() que pode receber várias notas de alunos e vai retornar um dicionário com as seguintes informações:
Quantidade de notas
A maior nota
A menor nota
A média da turma
A situação (opcional)
'''

def notas(*num,sit=False):
    '''
    -> Função para analisar notas e situações de vários alunos.
    :param num: Aceita uma ou diversas notas.
    :param sit: Valor opcional, indicando se deve ou não ter a situação adicionada ao programa.
    :return: Dícionario com informações sobre a situação da turma.
    '''
    turma = dict()
    turma['Total'] = len(num) 
    turma['Maior'] = max(num)
    turma['Menor'] = min(num)
    turma['Média']=  sum(num) / len(num)
    
    if sit:
        if turma['Média'] >= 7:
            turma['Situação'] = 'BOA'

        elif turma['Média'] >= 5:
            turma['Situação'] = 'RAZOAVEL'

        else:
            turma['Situação'] = 'RUIM'

    return turma

# Programa principal
resp = notas(8,4,3,sit=True)
print(resp)