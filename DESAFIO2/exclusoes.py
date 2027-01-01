from cadastros import livros, usuarios
from emprestimos import emprestimos
from validacoes import validar_codigo_consulta
from persistencia import salvar_dados
from utilidades import limpar_tela

def excluir_livros():

    while True:
        limpar_tela()
        print('{:=^40}'.format(' EXCLUSÃO DE LIVROS '))
        
