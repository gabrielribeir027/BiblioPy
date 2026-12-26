from utilidades import limpar_tela
from cadastros import livros
from emprestimos import emprestimos
from validacoes import validar_codigo_consulta

def consultar_livro():

    while True: # Cadastros seguidos!
        limpar_tela()
        print('{:=^40}'.format(' CONSULTA DE LIVROS '))

        if len(livros) == 0:
            print('AINDA SEM LIVROS CADASTRADOS! ')
            input('Pressione ENTER para continuar...')
            break
        
        else:
            opcao = str(input(f'Deseja consultar um livro? [S/N] ')).upper()
            while opcao not in ('S','N'):
                    opcao = str(input('ERRO! Deseja consultar? [S/N] ')).upper()    
            if opcao == 'N':
                break

            # Validação do código do livro!
            codigo = validar_codigo_consulta(livros, 'livro')

            for livro in livros:
                if livro['Codigo'] == codigo:

                    print('{:=^40}'.format(' INFORMAÇÕES DO LIVRO '))

                    # Print de INFO!
                    for chave, valor in livro.items():
                        print(f'\033[1;33m{chave}\033[m: {valor}')

                    # Print de INFO empréstimo!
                    print('{:=^40}'.format(' EXEMPLARES EMPRESTADOS '))
                    for emprestimo in emprestimos:
                        if emprestimo['Código do Livro'] == codigo:
                            emprestimo_encontrado = True

                            for chave, valor in emprestimo.items(): # Empréstimo!
                                print(f'\033[1;33m{chave}\033[m: {valor}')
                            print('=' * 40)

                    if not emprestimo_encontrado:
                        print('NENHUM EXEMPLAR EMPRESTADO NO MOMENTO!')

                    input('Pressione ENTER para continuar...')
                    break