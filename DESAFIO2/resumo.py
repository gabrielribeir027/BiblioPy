from cadastros import livros, usuarios 
from emprestimos import emprestimos
from utilidades import limpar_tela

def resumo_biblioteca():
    limpar_tela()
    print('{:=^40}'.format(' RESUMO DA BIBLIOTECA '))
    print(f'• A quantidade total de livros: {len(livros)}')
    print(f'• A quantidade total de usuários: {len(usuarios)}')
    print(f'• A quantidade total de empréstimos: {len(emprestimos)}')

    for emprestimo in emprestimos 

    input('Pressione ENTER para continuar...')