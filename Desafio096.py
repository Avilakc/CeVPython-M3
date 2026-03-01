'''Faça um programa que tenha uma função chamada área() que receba as dimensões de um terreno retangular(Largura e Comprimento) e mostre a área do terreno'''

def area(*num):
    a = float(input('LARGURA (m): '))
    b = float(input('COMPRIMENTO (m): '))
    print(f'A área de um terreno {a} X {b} é de {a*b} m².')
area()

'''def area(larg,comp):
    a = larg * comp
    print(f'A área de um terreno {larg} X {comp} é de {a}')

l = float(input('LARGURA (m): '))
c = float(input('COMPRIMENTO (m): '))
area(l,c)'''