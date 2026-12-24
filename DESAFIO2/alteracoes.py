from utilidades import limpar_tela
from cadastros import livros, usuarios
from validacoes import validar_codigo_consulta
from persistencia import salvar_dados       

def alterar_dados(dados, tipo):
    while True:
        limpar_tela()
        print('{:=^40}'.format(' ALTERAÇÃO DE DADOS '))
        
        if len(dados) == 0:
            print(f'AINDA SEM {tipo} CADASTRADO ')
            input('Pressione ENTER para continuar...')
            break
        else:
            