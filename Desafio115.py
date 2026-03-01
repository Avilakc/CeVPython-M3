'''crie um pequeno sistema modularizado que permita cadastrar pessoas pelo seu nome e idade em um arquivo de texto simples.

O sistema só vai ter 2 opções: cadastrar uma nova pessoa e listar todas as pessoas cadastradas.

'''
# Criar a função delete. Feito

# Transformar o programa em um CRUD
from sistema115 import *
from time import sleep
arq = 'cursoemvideo.txt'

if not verificar_arquivo(arq):
    criar_arquivo(arq)


while True:
    resposta = menu(['Ver Pessoas Cadastradas', 'Cadastrar nova Pessoa', 'Atualizar Pessoa', 'Deletar Pessoa', 'Sair do Sistema'])
    if resposta == 1:
        # listar conteúdo de um arquivo.
        ler_arquivo(arq)
    elif resposta == 2:
        # Cadastrar nova Pessoa.
        cabeçalho('NOVO CADASTRO')
        nome = str(input('Nome: '))
        idade = leiaint('Idade: ')
        cadastro(arq,nome,idade)
    elif resposta == 3:
        # Atualizar Pessoa.
        atualizar(arq)
    elif resposta == 4:
        # Deletar Pessoa.
        deletar(arq)
    elif resposta == 5:
        # Sair do Sistema.
        cabeçalho('Saindo do sistema... Até logo!')
        break
    else:
        # Opção invalida.
        print('\033[31mERRO! Digite uma opção válida!\033[m')
    sleep(1)