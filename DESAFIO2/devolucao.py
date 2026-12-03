from validacoes import validar_codigo_devolucao
from emprestimos import emprestimos
from utilidades import limpar_tela

def devolucao_livro():

    while True:
        limpar_tela()
        print('{:=^40}'.format(' DEVOLUÇÃO DE LIVROS '))
        opcao = str(input(f'Deseja devolver um livro? [S/N] ')).upper()
        while opcao not in ('S','N'):
                opcao = str(input('ERRO! Deseja emprestar? [S/N] ')).upper()    
        if opcao == 'N':
            break

        id_livro = validar_codigo_devolucao(emprestimos, 'Livro')
        id_usuario = validar_codigo_devolucao(emprestimos, 'Usuário')

        for emprestimo in emprestimos:
             if emprestimo['Código do Livro'] == id_livro and emprestimo['Código do Usuário'] == id_usuario:
