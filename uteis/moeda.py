def preço(p=0):
   f = (f'R${p:.2f}')
   return f

def metade(p=0,k=False):
   m = p / 2
   if k == True:
    f = (f'R${m:.2f}')
   else:
      f = (m)
   return f

def dobro(p=0,k=False):
    d = p * 2
    if k == True:
        f = (f'R${d:.2f}')
    else:
       f=(d)

    return f


def aumentar(p=0,taxa=0,k=False):
   a = p + p *(taxa / 100)
   if k == True:
    f = (f'R${a:.2f}')
   else:
      f = (a)
   return f

   
def diminuir(p=0,taxa=0,k=False):
   d = p- p*(taxa/100) 
   if k == True:
    f = (f'R${d:.2f}')
   else:
      f = d
   return f

def resumo(p=0,a=0,r=0):
   print('=' * 35)
   print('RESUMO DO VALOR'.center(35))
   print('=' * 35)
   print(f'Preço analisado: \t{preço(p)}')
   print(f'Dobro do preço: \t{dobro(p,True)}')
   print(f'Metade do preço: \t{metade(p,True)}')
   print(f'{a}% de aumento: \t{aumentar(p,a,True)}')
   print(f'{r}% de redução: \t{diminuir(p,r,True)}')
   print('=' * 35)
   return resumo





   