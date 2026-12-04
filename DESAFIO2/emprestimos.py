from cadastros import usuarios, livros
from validacoes import validar_codigo_emprestimos, validar_positivo
from utilidades import limpar_tela
from persistencia import salvar_dados, carregar_dados

emprestimos = carregar_dados('emprestimos.json')

def emprestimo_livro():

    while True:
        limpar_tela()
        print('{:=^40}'.format(' EMPRÉSTIMO DE LIVROS '))

        if len(livros) == 0:
            print('AINDA SEM LIVROS PARA REALIZAÇÃO DE EMPRÉSTIMO! ')
            input('Pressione ENTER para continuar...')
            break
        
        else:
            opcao = str(input(f'Deseja emprestar um livro? [S/N] ')).upper()
            while opcao not in ('S','N'):
                    opcao = str(input('ERRO! Deseja emprestar? [S/N] ')).upper()    
            if opcao == 'N':
                break
            print('\033[7m\033[1;30;33m DIGITE 0 PARA CANCELAR. \033[m')

            livro_emprestimo = validar_codigo_emprestimos(livros, 'livro')
            if livro_emprestimo is None:
                print('→ EMPRÉSTIMO CANCELADO COM SUCESSO. ') 
                input('Pressione ENTER para continuar...')
                continue
            
            livro_encontrado = False
            for livro in livros:
                if livro['Codigo'] == livro_emprestimo:
                    livro_encontrado = True
                    break
            if livro_encontrado:
                if livro['Disponiveis'] > 0:

                    usuario_emprestimo = validar_codigo_emprestimos(usuarios, 'usuário')
                    if usuario_emprestimo is None:
                        print('→ EMPRÉSTIMO CANCELADO COM SUCESSO. ') 
                        input('Pressione ENTER para continuar...')
                        continue
                    for usuario in usuarios:
                        if usuario['Codigo'] == usuario_emprestimo:
                            nome_usuario = usuario['Nome']
                            break

                    quantidade_emprestimo = validar_positivo('QUANTIDADE DE DIAS DE EMPRÉSTIMO')

                    titulo_livro = livro['Título']

                    dados_emprestimo = {
                                'Código do Usuário': usuario_emprestimo,
                                'Nome': nome_usuario,
                                'Código do Livro': livro_emprestimo,
                                'Título do Livro:': titulo_livro, 
                                'Dias de empréstimo': quantidade_emprestimo
                            }
                    
                    emprestimos.append(dados_emprestimo)

                    livro['Disponiveis'] -= 1
                    usuario['Emprestimos'] += 1
                    
                    salvar_dados('livros.json', livros)
                    salvar_dados('emprestimos.json',emprestimos)
                    salvar_dados('usuarios.json', usuarios)

                    print('='*40)
                    print('→ EMPRÉSTIMO REALIZADO COM SUCESSO. ') 
                    input('Pressione ENTER para continuar...')
                else:
                    print('LIVRO INDISPONÍVEL! ')
                    input('Pressione ENTER para continuar...')
                    continue