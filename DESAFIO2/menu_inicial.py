from cadastros import cadastro_livro, cadastro_usuario, livros, usuarios
from utilidades import limpar_tela
from listagens import listagem_cadastros
from emprestimos import emprestimo_livro
from devolucao import devolucao_livro
from consultas import consultar_livro
from resumo import resumo_biblioteca
from alteracoes import alterar_livros, alterar_usuarios
from exclusoes import excluir_livros

while True:
    limpar_tela()
    print('{:=^40}'.format(' BIBLIOPY | MENU PRINCIPAL ')) 
    print('''    1 - Cadastrar livro
    2 - Cadastrar usuário
    3 - Listar livros
    4 - Listar usuários
    5 - Realizar empréstimo
    6 - Realizar devolução
    7 - Consultar situação de um livro
    8 - Consultar resumo da biblioteca
    9 - Alterar cadastro de livro
    10 - Alterar cadastro de usuário
    11 - Excluir livro
    12 - Excluir usuário
    13 - Visualizar matriz de movimentação
    14 - Consultar análise estatística
    15 - Consultar ranking de livros
    16 - Realizar busca recursiva
    17 - Consultar soma recursiva de empréstimos
    18 - Gerar relatório consolidado
    0 - Encerrar aplicação''')
    print('='*40)

    try:
        opcao = int(input('Informe a opção desejada: '))
        if opcao < 0 or opcao > 18:
            print('OPÇÃO INVÁLIDA. ')
            input('Pressione ENTER para continuar...')
            continue
    except ValueError:
        print('APENAS NÚMEROS. ')
        input('Pressione ENTER para continuar...')
        continue

    match opcao:
        case 1:
            cadastro_livro()
        case 2:
            cadastro_usuario()
        case 3:
            listagem_cadastros(livros, 'LIVROS')
        case 4:
            listagem_cadastros(usuarios, 'USUÁRIOS')
        case 5:
            emprestimo_livro()
        case 6:
            devolucao_livro()
        case 7:
            consultar_livro()
        case 8:
            resumo_biblioteca()
        case 9: 
            alterar_livros(livros, 'LIVROS')
        case 10:
            alterar_usuarios(usuarios, 'USUÁRIOS')
        case 11:
            excluir_livros(livros, 'LIVROS')
        case 0:
            print('PROGRAMA FINALIZADO...')
            break
    