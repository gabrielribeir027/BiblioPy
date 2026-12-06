from cadastros import livros, usuarios 
from emprestimos import emprestimos
from utilidades import limpar_tela

def resumo_biblioteca():
    limpar_tela()
    print('{:=^40}'.format(' RESUMO DA BIBLIOTECA '))
    print(f'• A quantidade total de livros: {len(livros)}')
    print(f'• A quantidade total de usuários: {len(usuarios)}')
    print(f'• A quantidade total de empréstimos: {len(emprestimos)}')

    tot_disponiveis = 0
    for livro in livros:
        tot_disponiveis += livro['Disponiveis'] 
    print(f'• A quantidade total de exemplares disponíveis: {tot_disponiveis}')
    
    print(f'• A quantidade total de exemplares emprestados: {len(emprestimos)}')

    input('Pressione ENTER para continuar...')