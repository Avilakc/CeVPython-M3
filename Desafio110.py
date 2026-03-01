'''Adicione ao módulo moeda.py criado nos desafios anteriores, uma função chamada resumo(), 
que mostre na tela algumas informações geradas pelas funções que já temos no módulo até aqui 
(metade, dobro, aumento e redução).'''
from uteis import moeda
p = float(input('Digite o preço: R$'))
moeda.resumo(p,80,35)