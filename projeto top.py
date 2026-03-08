from datetime import datetime
opcao=''
estoque={}
historico=[]
cad_produto={}
cad_func={}
senha_adm='1234'
def menu(): #função para chamar o menu
    print('========MENU PRINCIPAL========     ')
    print(' 1-Cadastrar Funcionário:')
    print(' 2-Cadastrar Produto:')
    print(' 3-Entrada de Produtos:')
    print(' 4-Saida de Produtos:')
    print(' 5-Mostrar Histórico:')
    print(' 6-Mostrar Estoque:')
    print(' 0-Encerrar Sessão:')

def cadastrar_funcionario():#função para cadastro com senha
    senha = input('Digite sua senha do administrador:')

    if senha == senha_adm:
        func=input('Digite o nome do funcionario:').strip().lower()#funções para tirar espaço e deixar tudo minúscula
        cod_func=input('Atribua um codigo ao funcionário:').strip().lower()
        while cod_func  in cad_func:# aqui um loop para verificar se já não existe o código
            print('Código ja existe')
            cod_func = input('Digite outro código: ').strip().lower()
        cad_func[cod_func]=func#adiciona no dicionário o código e o nome
        print('Funcionário cadastrado com sucesso!')
        data_hora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')#formata data e hora
        historico.append(['cadastro_funcionario',#cadastra as informações no historico
                          cod_func,
                          func,
                          data_hora])
        return

    else:
        print('Senha incorreta!')
        print('Voltando ao menu principal')
        return



def cadastrar_produto():# cadastro de produto com validação de senha
    senha = input('Digite sua senha do administrador: ')
    if senha == senha_adm:
        produto=input('Digite o nome do produto:').strip().lower()
        cod_produto=input('Atribua um código ao produto:').strip().lower()
        while cod_produto in cad_produto:#verifica se já não existe o mesmo código
            print('Código ja existe')
            cod_produto=input('Digite outro código: ').strip().lower()
        cad_produto[cod_produto]=produto #adiciona o código e o nome ao dicionário
        print('Produto cadastrado com sucesso!')
        data_hora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')#formata data e hora
        historico.append(['cadastro_produto',#adiciona as informações ao historico
                          cod_produto,
                          produto,
                          data_hora])
        return
    else:
        print('Senha incorreta!')
        print('Voltando ao menu principal')
        return


def entrada_produtos():#entrada de produtos com código pessoal de funcionário
    cod = input('Digite seu código de funcionário: ').strip().lower()

    while True:#loop para validação do código funcionário
        if cod == '0':#opção para encerrar função
            print('Operação cancelada')
            return

        if cod in cad_func: #verifica se o código foi cadastrado
            print('Funcionário validado com sucesso!')
            break
        else:
            cod = input('Código inválido, digite novamente ou 0 para sair: ').strip().lower()

    while True:#loop para validação doo código do produto
        cod_produto = input('Digite o codigo do produto: ').strip().lower()

        if cod_produto in cad_produto:#verifica se o código do produto foi cadastrado
            qtd_produto=input('Quantidade de produto: ')

            if  qtd_produto.isdigit():#so deixa adicionar valor numérico não letras
                qtd_produto=int(qtd_produto)

            else:
                print('Quantidade invalida,apenas números')
                continue

            if qtd_produto>0:#primeiro valida se não e negativo
                if cod_produto not in estoque:#depois se o produto já está no estoque para adicionar
                    estoque[cod_produto] = 0

                estoque[cod_produto]+=qtd_produto#aqui se já em estoque so adiciona quantidade
                print('Estoque atualizado com sucesso!')
                data_hora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')  # formata data e hora
                historico.append(['entrada_produto',  # adiciona as informações ao historico
                                  cod_produto,
                                  'func: '+
                                  cod,
                                  data_hora])
                break
            else:
                print('Valor invalido')
        else:
            print('Código invalido')
            continue


def saida_de_produtos():#saida de produtos com código do funcionario
    cod = input('Digite seu código de funcionário: ').strip().lower()

    while True:#loop para validar código do funcionario
        if cod =='0':
          print('Operação cancelada')
          return

        if cod in cad_func:#verifica se o codigo esta cadastrado
            print('Funcionário validado com sucesso!')
            break

        else:
            cod=input('Código invalido, digite novamente ou 0 para sair: ').strip().lower()

    while True:#loop para validar código do produto
        cod_produto = input('Digite o codigo do produto: ').strip().lower()

        if cod_produto in cad_produto:#verifica se o código esta cadastrado
            if cod_produto not in estoque:
                print('Produto sem estoque')
                return
            qtd_produto=input('Quantidade de produto para sair: ').strip()

            if not qtd_produto.isdigit():#impede de digitar letra na quantidade
                print('Quantidade invalida')
                continue
            qtd_produto=int(qtd_produto)

            if qtd_produto<=0:#impede de digitar valor negativo
                print('Quantidade deve ser maior que 0')
                continue

            if qtd_produto>estoque[cod_produto]:#impede de deixar estoque negativo
                print('Estoque insuficiente')
                return

            estoque[cod_produto]-=qtd_produto
            print('Saida realizada com sucesso!')
            data_hora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')  # formata data e hora
            historico.append(['saida_produto',  # adiciona as informações ao historico
                              cod_produto,
                              'func: '+cod,
                              data_hora])
            break

        else:
            print('Código invalido')
            continue


def mostrar_historico():
    if not historico:
        print('Histórico vazio')
        return

    for h in historico:
        print(f'{h[3]} | {h[0]} | Código: {h[1]} | Detalhe: {h[2]}')


def mostrar_estoque():
    if not estoque:
        print('Estoque vazio')
        return

    print('--- ESTOQUE ATUAL ---')
    for cod, qtd in estoque.items():
        nome = cad_produto.get(cod, 'Produto não cadastrado')
        print(f'Código: {cod} | Produto: {nome} | Quantidade: {qtd}')


while opcao!='0':
    menu()
    opcao=input('Digite uma opção:')
    if opcao == '1':
        cadastrar_funcionario()

    elif opcao == '2':
        cadastrar_produto()

    elif opcao == '3':
        entrada_produtos()

    elif opcao == '4':
        saida_de_produtos()

    elif opcao == '5':
        mostrar_historico()

    elif opcao == '6':
        mostrar_estoque()

    elif opcao == '0':
        print('Saindo do programa')

    else:
        print('Comando invalido')

