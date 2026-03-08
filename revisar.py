from time import sleep
estoque = {
    "arroz": 10,
    "feijao": 5,
    "macarrao": 8
}

while True:
    print("\n1 - Vender produto")
    print("2 - Ver estoque")
    print("3 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        produto = input("Digite o produto: ").strip().lower()

        if produto in estoque:
            quantidade = input("Quantidade: ")

            if not quantidade.isnumeric():
                print("Voce nao usou um numero")
            else:
                quantidade = int(quantidade)

                if quantidade <= 0:
                    print("Quantidade invalida")

                elif quantidade > estoque[produto]:
                    print("Quantidade indisponivel")

                else:
                    estoque[produto] -= quantidade
                    print("Venda realizada")

                    if estoque[produto] == 0:
                        print("Estoque zerado!")

        else:
            print("Produto nao encontrado")

    elif opcao == "2":
        for produto, qtd in estoque.items():
            print(produto, "-", qtd)

    elif opcao == "3":
        print("Saindo...")
        sleep(2)
        print("sistema encerrado com sucesso")
        break

    else:
        print("Opcao invalida")