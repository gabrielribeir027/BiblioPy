from utilidades import limpar_tela
from cadastros import livros, usuarios
from validacoes import validar_codigo_consulta
from persistencia import salvar_dados       

def alterar_dados(dados, tipo):
    while True:
        limpar_tela()
        print('{:=^40}'.format(' ALTERAÇÃO DE DADOS '))
        
        if len(dados) == 0:
            print(f'AINDA SEM {tipo} CADASTRADO ')
            input('Pressione ENTER para continuar...')
            break
        else:
            opcao = str(input(f'Deseja emprestar um livro? [S/N] ')).upper()
            while opcao not in ('S','N'):
                    opcao = str(input('ERRO! Deseja emprestar? [S/N] ')).upper()    
            if opcao == 'N':
                break
            codigo = validar_codigo_consulta(livros, 'livro')
            print('{:=^40}'.format(' INFORMAÇÕES ATUAIS '))
            for chave, valor in codigo.items():
                print(f'{chave}: {valor}')

            