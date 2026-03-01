'''Adapte o código do desafio 107, criando uma função adicional chamada moeda() que consiga mostrar os valores como um valor monetário formatado (ex: R$100,00).
'''
from uteis import moeda

p = float(input('Digite o preço: R$'))
print(f'A metade de {moeda.preço(p)} é {moeda.preço(moeda.metade(p))}')
print(f' O dobro de {moeda.preço(p)} é {moeda.preço(moeda.dobro(p))}')
print(f'Aumentando 10%, temos {moeda.preço(moeda.aumentar(p,10))}')
print(f'Reduzindo 13%, temos {moeda.preço(moeda.diminuir(p,13))}')