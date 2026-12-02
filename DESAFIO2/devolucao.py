from validacoes import validar_codigo_devolucao
from emprestimos import emprestimos

def devolucao_livro():
    id_livro = validar_codigo_devolucao(emprestimos, 'Livro')
    id_usuario = validar_codigo_devolucao(emprestimos, 'Usuário')