from datetime import datetime

estoque = {}


try:
    with open('estoque.txt', 'r') as arquivo:
        for linha in arquivo:
            produto, qtd = linha.strip().split(';')
            estoque[produto] = int(qtd)
except FileNotFoundError:
    estoque = {}
opcao = 0

while opcao != 4:
    print('\n1 - Cadastrar produto')
    print('2 - Listar estoque')
    print('3 - Dar saida')
    print('4 - Sair')


    while True:
        try:
            opcao = int(input('Escolha uma opcao: '))
            break
        except ValueError:
            print('Opcao invalida,digte um numero valido')


    if opcao == 1:
        produto = input('Nome do produto: ')
        while True:
            try:
                qtd = int(input('Quantidade: '))
                break
            except ValueError:
                print('valor invalido,digite um numero inteiro')

        if produto in estoque:
            estoque[produto] += qtd
        else:
            estoque[produto] = qtd

        print('Produto cadastrado')

    elif opcao == 2:
        for p in estoque:
            print(p, '-', estoque[p])

    elif opcao == 3:
        prod = input('Produto para saida: ')
        while True:
            try:
                qtd = int(input('Quantidade para saida: '))
                break
            except ValueError:
                print('valor invalido,digite um numero inteiro')

        if prod not in estoque:
            print('Produto nao encontrado')

        elif estoque[prod] < qtd:
            print('estoque insuficiente')

        else:
           estoque[prod] -= qtd
           print('Saida registrada em', datetime.now())

    elif opcao == 4:
        with open('estoque.txt', 'w') as arquivo:
            for produto in estoque:
                arquivo.write(produto + ';' + str(estoque[produto]) + '\n')

        print('Estoque salvo com sucesso')
        print('Encerrando sistema')


    else:
        print('Opcao invalida')
