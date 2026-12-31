from utilidades import limpar_tela
from cadastros import livros, usuarios, categorias_livros
from validacoes import validar_codigo_consulta, validar_entrada, validar_tipos, validar_positivo
from persistencia import salvar_dados 
from emprestimos import emprestimos      

def alterar_dados(dados, tipo):
    while True:
        # limpar_tela()
        print('{:=^40}'.format(' ALTERAÇÃO DE DADOS '))
        
        if len(dados) == 0:
            print(f'AINDA SEM {tipo} CADASTRADO ')
            input('Pressione ENTER para continuar...')
            break
        else:
            opcao_livro = str(input(f'Deseja alterar algum cadastro? [S/N] ')).upper() 
            while opcao_livro not in ('S','N'):
                    opcao_livro = str(input('ERRO! Deseja alterar? [S/N] ')).upper()    
            if opcao_livro == 'N':
                break
  
            codigo = validar_codigo_consulta(dados, tipo)
            limpar_tela()


            # Menu de livros, opções de alteração!
            while True:
                limpar_tela()
        
                for dado in dados:
                    if dado['Codigo'] == codigo:
                        break

                print('{:=^40}'.format(' INFORMAÇÕES ATUAIS '))
                for chave, valor in dado.items():
                    print(f'\033[1;33m{chave}\033[m: {valor}')  

                if tipo == 'LIVROS':
                    print('{:=^40}'.format(' ALTERAÇÃO DE LIVRO '))
                    print('''    1 - Título
    2 - Autor
    3 - Categoria
    4 - Quantidade
    0 - Voltar ''')
                    
                    # Tratamento de erros do menu!
                    try:
                        opcao_livro = int(input('Informe a opção desejada: '))

                        if opcao_livro < 0 or opcao_livro > 4:
                            print('OPÇÃO INVÁLIDA. ')
                            input('Pressione ENTER para continuar...')
                            continue
                    except ValueError:
                        print('APENAS NÚMEROS. ')
                        input('Pressione ENTER para continuar...')
                        continue

                    match opcao_livro:
                        case 0:
                            break
                        case 1:
                            titulo = validar_entrada('TÍTULO DA OBRA')

                            dado['Título'] = titulo

                            # Atualização de dados empréstimos!
                            for emprestimo in emprestimos:
                                if emprestimo['Código do Livro'] == codigo:
                                    emprestimo['Título do Livro'] = titulo

                            salvar_dados('livros.json', livros)
                            salvar_dados('emprestimos.json', emprestimos)
                            print('TÍTULO ALTERADO COM SUCESSO!')
                            
                        case 2:
                            autor = validar_entrada('AUTOR')
                            dado['Autor'] = autor
                            salvar_dados('livros.json', livros)
                            print('AUTOR ALTERADO COM SUCESSO!')

                        case 3:
                            categoria = validar_tipos('CATEGORIA', categorias_livros)
                            dado['Categoria'] = categoria
                            salvar_dados('livros.json', livros)
                            print('CATEGORIA ALTERADA COM SUCESSO!')

                        case 4:
                            quantidade = validar_positivo('QUANTIDADE DE EXEMPLARES')

                            emprestados = dado['Quantidade'] - dado['Disponiveis']
                            if quantidade < emprestados:
                                print('QUANTIDADE INVÁLIDA.')
                                input('Pressione ENTER para continuar...')
                                continue
                            else:
                                dado['Quantidade'] = quantidade
                                dado['Disponiveis'] = quantidade - emprestados

                                salvar_dados('livros.json', livros)
                                print('QUANTIDADE ALTERADA COM SUCESSO!')

                    input('Pressione ENTER para continuar...')

                # Menu de usuários, opções de alteração!
                else:
                    print('{:=^40}'.format(' ALTERAÇÃO DE USUÁRIO '))
                    print('''    1 - Nome
    2 - Tipo de usuário
    3 - Curso ou setor
    0 - Voltar ''')
                    # Tratamento de erros do menu!
                    try:
                        opcao_usuario = int(input('Informe a opção desejada: '))

                        if opcao_usuario < 0 or opcao_usuario > 4:
                            print('OPÇÃO INVÁLIDA. ')
                            input('Pressione ENTER para continuar...')
                            continue
                    except ValueError:
                        print('APENAS NÚMEROS. ')
                        input('Pressione ENTER para continuar...')
                        continue 

                    match opcao_usuario:
                        case 0:
                            break
                        case 1:
                            nome = validar_entrada('NOME COMPLETO DO USUÁRIO')

                            dado['Nome'] = nome
                            
