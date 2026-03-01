'''Crie um programa onde o usuário digite uma expressão qualquer que use parênteses.
Seu aplicativo deverá analisar se a expressão passada está com os parênteses abertos e fechados na ordem correta.
E informar se a expressão está correta ou incorreta'''
# if % 2 == 0
#Tentar contabilizar com string
# Feito sem utilizar lista

'''l = []
e = str(input('Digite uma expressão: '))
tp = e.count('(')
te = e.count(')')
l.append(tp)
l.append(te)
if tp == te:
    print('Sua Expressão está Correta!')
else:
    print('Sua Expressão está Incorreta!')'''

e = str(input('Digite uma expressão: '))
tp = e.count('(')
te = e.count(')')
if tp == te:
    print('Sua Expressão está Correta!')
else:
    print('Sua Expressão está Incorreta!')