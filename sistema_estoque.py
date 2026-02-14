"""
Sistema de Controle de Estoque
Desenvolvido por Wallace Cerqueira

Funcionalidades:
- Cadastro de funcionário
- Cadastro de produto
- Entrada de estoque
- Saída de estoque
- Histórico de movimentações
"""


usuario1='admin'
senha1='1234'
cadastro_funcionario={}
cadastro_produto={}
estoque={}
historico=[]

def menu():# funcao menu
    print('='*25)
    print('1- cadastrar funcionário')
    print('2- cadastrar produtos')
    print('3- entrada de produtos')
    print('4- saida do produto')
    print('5- mostrar estoque')
    print('6- mostrar histórico')
    print('7- encerrar programa')
    print('='*25)


def login():# funcao login
    usuario = input('digite seu login:').strip().lower()
    senha = input('digite sua senha:').strip()
    if usuario==usuario1 and senha==senha1:#valida se esta certo e retorna verdadeiro ou falso
        return True
    else:
        return False



def cadastrar_funcionario():# funcao para cadastrar funcionario
 funcionario = input('digito o nome do funcionario:').strip().lower()
 codigo = input('atribua um codigo ao funcionario:').strip()
 cadastro_funcionario[codigo]=funcionario# aqui ele adiciona o codigo e o nome no dicionario
 print('funcionario cadastrado com sucesso')
 historico.append({
                        'tipo': 'cadastro funcionario',# adiciona as informacoes ao historico
                            'codigo':codigo,
                    'nome': cadastro_funcionario[codigo],
                              })


def cadastrar_produto():# funcao para cadastrar produtos
     produto = input('digite o nome do produto:').strip().lower()
     codigo = input('digite o codigo do produto:').strip()
     cadastro_produto[codigo]=produto# aqui adiciona o codigo e o nome ao dicionario
     print('produto cadastrado com sucesso')
     historico.append({
                        'tipo': 'cadastro produto',# adiciona as informacoes ao historico
                            'codigo':codigo,
                        'produto': cadastro_produto[codigo],
                              })



def entrada_produto():# funcao para adicionar produtos
    codigo = input('digite o codigo do produto:').strip()
    if codigo in cadastro_produto:# valida se o codigo do produto foi cadastrado
        qtd=int(input('digite quantidade de produto:'))
        if qtd <= 0:
            print("quantidade invalida")
            return
        if codigo not in estoque:# verificacao se esta no estoque para somar ou adicionar
            estoque[codigo]=qtd
            print('produto adicionado com sucesso')
            historico.append({
                        'tipo': 'entrada',# adiciona as informacoes ao historico
                            'codigo':codigo,
                            'produto': cadastro_produto[codigo],
                              'qtd': qtd})

        else:
            estoque[codigo]+=qtd
            print('produto adicionado com sucesso')
            historico.append({
                        'tipo': 'entrada',# adiciona as informacoes ao historico
                            'codigo':codigo,
                              'qtd': qtd})

    else:
        print('produto nao encontrado')


def sair_produto():# funcao para sair produto
    codigo = input('digite o codigo do produto:')
    if codigo not in cadastro_produto:# valida se o codigo  esta no cadastro
        print('produto nao encontrado')
        return
    if codigo not in estoque:# valida se tem estoque para sair
        print('produto nao encontrado')
        return

    qtd = int(input('digite quantidade do produto vai sair:'))
    if qtd <= 0:
        print("quantidade invalida")
        return
    if qtd > estoque[codigo]:#valida se a quantidade nao e maior que o estoque
            print('estoque insuficiente')
            return
    estoque[codigo] -= qtd
    print('saida de produto com sucesso')
    historico.append({
                        'tipo': 'saida',# adiciona as informacoes ao historico
                            'codigo':codigo,
                        'produto': cadastro_produto[codigo],
                              'qtd': qtd})



def codigo_funcionario():# codigo para validar codigo funcionario
    codigo = input('digite o codigo do funcionario:')
    if codigo in cadastro_funcionario:# verifica se foi cadastrado o codigo e retorna true ou false
        return True
    else:
        return False


def mostrar_estoque():# funcao mostrar estoque
    if not estoque:
        print("estoque vazio")
        return

    for codigo, qtd in estoque.items():
        nome = cadastro_produto[codigo]
        print(nome, ":", qtd)


def mostrar_historico():# funcao mostrar historico
    if not historico:
        print("historico vazio")
        return

    for item in historico:
        print('Tipo:', item['tipo'])
        print('Codigo:', item['codigo'])

        if 'qtd' in item:
            print('qtd:', item['qtd'])

        if 'produto' in item:
            print('Produto:', item['produto'])

        if 'nome' in item:
            print('Nome:', item['nome'])

        print("-" * 20)



while True:#loop do menu enquanto nao digitar para encerrar
    menu()
    opcao=input('escolha uma opcao:')
    if opcao=='1':
        if login ():
            cadastrar_funcionario()
        else:
            print('funcionario nao autorizado')
            print('voltando ao menu')

    elif opcao=='2':
        if login():
            cadastrar_produto()
        else:
            print('funcionario nao autorizado')
            print('voltando ao menu')

    elif opcao=='3':
        if codigo_funcionario():
            entrada_produto()
        else:
            print('funcionario nao autorizado')
            print('voltando ao menu')

    elif opcao=='4':
        if codigo_funcionario():
            sair_produto()
        else:
            print('funcionario nao autorizado')
            print('voltando ao menu')

    elif opcao=='5':
        if codigo_funcionario():
            mostrar_estoque()
        else:
            print('funcionario nao autorizado')
            print('voltando ao menu')

    elif opcao=='6':
        if codigo_funcionario():
            mostrar_historico()
        else:
            print('funcionario nao autorizado')
            print('voltando ao menu')

    elif opcao=='7':
        print('encerrando....')
        break

    else:
        print('comando invalido')




