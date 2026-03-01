'''Crie um programa que tenha uma tupla totalmente preenchida com uma contagem por extenso, de zero até vinte.
 Seu programa deverá ler um número pelo teclado entre 0 a 20 e mostrá-lo por extenso.'''
#Possíveis Melhorias: Perguntar ao usuário se ele deseja ler mais números e contar quantos números foram lidos.
# Melhoria realizada!

'''lista = ('Zero', 'Um', 'Dois', 'Tres', 'Quatro', 'Cinco', 'Seis', 'Sete', 'Oito', 'Nove', 'Dez',
 'onze', 'Doze', 'Treze', 'Quatorze', 'Quinze', 'Dezesseis', 'Dezesete', 'Dezoito', 'Dezenove', 'Vinte')

while True:
    lt = int(input('Você pode ler números de 0 a 20! Qual número você deseja ler? '))
    if 0 <= lt <= 20:
        break
print(f'Você digitou o número {lista[lt]}')'''

lista = ('Zero', 'Um', 'Dois', 'Tres', 'Quatro', 'Cinco', 'Seis', 'Sete', 'Oito', 'Nove', 'Dez',
 'onze', 'Doze', 'Treze', 'Quatorze', 'Quinze', 'Dezesseis', 'Dezesete', 'Dezoito', 'Dezenove', 'Vinte')
c=0
while True:
    lt = int(input('Você pode ler números de 0 a 20! Qual número você deseja ler? '))
    c+=1
    print(f'Você digitou o número {lista[lt]}')
    rsp = str(input('Deseja ler mais números? [S/N]: ')).lower()
    if rsp == 'n':
        break
print(f'Programa encerrado! Foram lidos: {c} números.')