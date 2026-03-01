from .interface import *

def verificar_arquivo(nome):
    try:
        arquivo = open(nome,'rt')
    except FileNotFoundError:
        return False
    else:
        return True
    

def criar_arquivo(nome):
    try:
        arquivo = open(nome,'wt+')
        arquivo.close()
    except:
        print('Houve um ERRO na criação do arquivo!')
    else:
        print(f'Arquivo {nome} criado com sucesso!')


def ler_arquivo(nome):
    try:
        arquivo = open(nome,'rt')
    except:
        print(f'ERRO na leitura do arquivo: {nome}')
    else:
        cabeçalho('PESSOAS CADASTRADAS')
        c = 1
        for linha in arquivo:
            dado = linha.split(';')
            dado[1] = dado[1].replace('\n', '')
            print(f'\033[32m[{c}]\033[m {dado[0]:<20} {dado[1]:>3} Anos')
            c+=1
    finally:
            arquivo.close()


def cadastro(arq,nome='desconhecido',idade=0):
    try:
        arquivo=open(arq,'at')
    except:
        print('Houve um ERRO na abertura do arquivo!')
    else:
        try:
            if nome == '':
                nome = 'desconhecido'
            arquivo.write(f'{nome};{idade}\n')
        except:
            print('Houve um ERRO na adição dos dados!')
        else:
            print(f'Novo registro de {nome} adicionado!')
            arquivo.close()

def deletar(arq):
    try:
        arquivo = open(arq, 'rt')
        linhas = arquivo.readlines()
        arquivo.close()
    except:
        print(f'ERRO na leitura do arquivo: {arq}')
        return
    
    cabeçalho('DELETAR PESSOA')
    ler_arquivo(arq)
    
    try:
        indice = leiaint('Digite o índice da pessoa a deletar: ')
        if indice < 1 or indice > len(linhas):
            print('\033[31mERRO! Índice inválido!\033[m')
            return
        
        linhas.pop(indice - 1)
        
        arquivo = open(arq, 'wt')
        arquivo.writelines(linhas)
        arquivo.close()
        
        print(f'\033[32mPessoa deletada com sucesso!\033[m')
    except:
        print('\033[31mERRO ao deletar a pessoa!\033[m')


def atualizar(arq):
    try:
        arquivo = open(arq, 'rt')
        linhas = arquivo.readlines()
        arquivo.close()
    except:
        print(f'ERRO na leitura do arquivo: {arq}')
        return
    
    cabeçalho('ATUALIZAR CADASTRO')
    ler_arquivo(arq)
    
    try:
        indice = leiaint('Digite o índice da pessoa a atualizar: ')
        if indice < 1 or indice > len(linhas):
            print('\033[31mERRO! Índice inválido!\033[m')
            return
        
        opcao = menu(['Nome', 'Idade'])
        
        dados = linhas[indice - 1].strip().split(';')
        
        if opcao == 1:
            novo_nome = str(input('Digite o novo nome: '))
            if novo_nome == '':
                novo_nome = 'desconhecido'
            linhas[indice - 1] = f'{novo_nome};{dados[1]}\n'
            print(f'\033[32mNome atualizado para: {novo_nome}\033[m')
        elif opcao == 2:
            nova_idade = leiaint('Digite a nova idade: ')
            linhas[indice - 1] = f'{dados[0]};{nova_idade}\n'
            print(f'\033[32mIdade atualizada para: {nova_idade}\033[m')
        else:
            print('\033[31mERRO! Opção inválida!\033[m')
            return
        
        arquivo = open(arq, 'wt')
        arquivo.writelines(linhas)
        arquivo.close()
        
    except:
        print('\033[31mERRO ao atualizar a pessoa!\033[m')