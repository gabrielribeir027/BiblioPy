from cadastros import livros, usuarios
from emprestimos import emprestimos
from validacoes import validar_codigo_consulta
from persistencia import salvar_dados
from utilidades import limpar_tela

def excluir_livros(dados, tipo):

    while True:
        limpar_tela()
        print('{:=^40}'.format(' EXCLUSÃO DE LIVROS '))
        
        if len(dados) == 0:
            print(f'AINDA SEM {tipo} PARA EXCLUSÃO! ')
            input('Pressione ENTER para continuar...')
            break

        else:
            opcao = str(input('Deseja excluir um livro? [S/N] ')).upper()
            while opcao not in ('S','N'):
                opcao = str(input('ERRO! Deseja excluir? [S/N] ')).upper()    
            if opcao == 'N':
                break

            codigo = validar_codigo_consulta(dados, tipo)

            emprestimo_ativo = False
            for emprestimo in emprestimos:
                if emprestimo['Código do Livro'] == codigo:
                    emprestimo_ativo = True

            if emprestimo_ativo:
                print('EXISTEM EMPRÉSTIMOS ATIVOS! NÃO É POSSÍVEL FAZER A EXCLUSÃO..')
                input()

            else:
                print('POSSÍVEL EXLUSÃO! ')
                input()


        
