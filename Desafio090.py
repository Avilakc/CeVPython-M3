''' Faça um  programa que leia nome e média de um aluno, guardando também a situação em um dicionário.
No final, mostre o conteúdo da estrutura na tela.

'''
boletim = { }

boletim ['Nome'] = str(input('Nome do aluno: '))
boletim['Media'] = float(input('Média do aluno: '))

if boletim['Media'] >= 7.0:
    boletim['Situação'] = 'Aprovado'
else:
    boletim['Situação'] = 'Reprovado'

print(f'O Nome do Aluno é {boletim['Nome']}')
print(f'A Média do Aluno é: {boletim['Media']}')
print(f'A Situação do Aluno é {boletim['Situação']}')