from utilidades import limpar_tela
from cadastros import livros
from emprestimos import emprestimos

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

            try:
                codigo_busca = int(input('Informe o código do livro: '))

                for livro in livros:
                    if livro['Codigo'] == codigo_busca:

                        print('{:=^40}'.format(' INFORMAÇÕES DO LIVRO '))

                        for chave, valor in livro.items():
                            print(f'\033[1;33m{chave}\033[m: {valor}')

                        print('{:=^40}'.format(' EXEMPLARES EMPRESTADOS '))
                        for emprestimo in emprestimos:
                            if emprestimo['Código do Livro'] == codigo_busca:
                                emprestimo_encontrado = True

                                print(f"\033[1;33m Usuário \033[m: {emprestimo['Nome']}")
                                print(f"\033[1;33m Código do usuário \033[m: {emprestimo['Código do Usuário']}")
                                print(f"\033[1;33m Dias de empréstimo \033[m: {emprestimo['Dias de empréstimo']}")
                                print('=' * 40)

                        if not emprestimo_encontrado:
                            print('NENHUM EXEMPLAR EMPRESTADO NO MOMENTO!')

                        input('Pressione ENTER para continuar...')
                        break
                else:
                    print('CÓDIGO NÃO ENCONTRADO! ')
                    input('Pressione ENTER para continuar...')

            except ValueError:
                print('APENAS NÚMEROS! ')
                input('Pressione ENTER para continuar...')
                    