'''Crie um programa que leia nome e duas notas de vários alunos e guarde tudo em uma lista composta.
No final, mostre um boletim contendo a média de cada um e permitindo que o usuário possa mostrar as notas de cada aluno individualmente.
(utilizar uma flag na segunda parte do desafio (mostrar as notas individuais))'''

lista = list()

while True:
    nome = str(input('Nome: '))
    nota1 = float(input('Primeira Nota: '))
    nota2 = float(input('Segunda Nota: '))
    media = (nota1 + nota2) / 2
    lista.append([nome, [nota1, nota2], media])
    rsp = str(input('Deseja adicionar mais um aluno: [S/N]: ')).strip()
    if rsp in 'Nn':
        break
print('='*20)
print(f'{'NO':<4} {'NOME':<4} {'MEDIA':>6}')
for i, c in enumerate(lista):
    print(f'{i:<4} {c[0]:<6} {c[2]:>6}')
print('='*20)
while True:
    ind = int(input('Você deseja ver as notas de qual alunos? (999 PARA PARAR): '))
    if ind <= len(lista):
        print(f' As notas do aluno {lista[ind][0]} foram: {lista[ind][1]}')
    if ind == 999:
        break

print('Programa Encerrado!')