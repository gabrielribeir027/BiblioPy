from validacoes import validar_codigo_devolucao
from emprestimos import emprestimos, livros
from utilidades import limpar_tela
from persistencia import salvar_dados

def devolucao_livro():

    while True:
        limpar_tela()
        print('{:=^40}'.format(' DEVOLUÇÃO DE LIVROS '))

        if len(emprestimos) == 0:
            print('AINDA SEM EMPRÉSTIMOS REALIZADOS! ')
            input('Pressione ENTER para continuar...')
            break

        else: 
            opcao = str(input(f'Deseja devolver um livro? [S/N] ')).upper()
            while opcao not in ('S','N'):
                    opcao = str(input('ERRO! Deseja devolver? [S/N] ')).upper()    
            if opcao == 'N':
                break

            print('\033[7m\033[1;30;33m DIGITE 0 PARA CANCELAR. \033[m')

            id_livro = validar_codigo_devolucao(emprestimos, 'Livro')
            if id_livro is None:
                print('='*40) 
                print('→ DEVOLUÇÃO CANCELADA COM SUCESSO. ') 
                input('Pressione ENTER para continuar...')
                continue

            id_usuario = validar_codigo_devolucao(emprestimos, 'Usuário')
            if id_usuario is None:
                print('='*40)
                print('→ DEVOLUÇÃO CANCELADA COM SUCESSO. ') 
                input('Pressione ENTER para continuar...')
                continue

            devolucao_realizada = False
            for indice, emprestimo in enumerate(emprestimos):
                if emprestimo['Código do Livro'] == id_livro and emprestimo['Código do Usuário'] == id_usuario:
                    
                    livro_encontrado = False
                    for livro in livros:
                        if livro['Codigo'] == id_livro:
                            livro['Disponiveis'] += 1
                            livro_encontrado = True
                            break

                    if livro_encontrado:
                        del emprestimos[indice]
                        salvar_dados('livros.json', livros)
                        salvar_dados('emprestimos.json', emprestimos)

                        print('='*40)
                        print('→ DEVOLUÇÃO REALIZADA COM SUCESSO. ') 
                        input('Pressione ENTER para continuar...')

                        devolucao_realizada = True

                        break
                    
            if not devolucao_realizada:
                print('='*40)
                print('INFORMAÇÕES INVÁLIDAS!')
                input('Pressione ENTER para continuar...')
                continue
                  