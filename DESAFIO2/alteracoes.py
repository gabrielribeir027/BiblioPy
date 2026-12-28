from textwrap import dedent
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
            opcao = str(input(f'Deseja alterar algum cadastro? [S/N] ')).upper() 
            while opcao not in ('S','N'):
                    opcao = str(input('ERRO! Deseja emprestar? [S/N] ')).upper()    
            if opcao == 'N':
                break
                
            codigo = validar_codigo_consulta(dados, tipo)

            print('{:=^40}'.format(' INFORMAÇÕES ATUAIS '))
            for dado in dados:
                if dado['Codigo'] == codigo:
                    for chave, valor in dado.items():
                        print(f'\033[1;33m{chave}\033[m: {valor}')  

            if tipo == 'LIVROS':
                while True:
                    print('{:=^40}'.format(' ALTERAÇÃO DE LIVRO '))
                    print('''    1 - Título
    2 - Autor
    3 - Categoria
    4 - Quantidade
    0 - Voltar ''')
                    opcao = int(input('Informe a opção desejada: '))

                    match opcao:
                        case 0:
                            break
                        case 1:

                            input('Pressione ENTER para continuar...')
     