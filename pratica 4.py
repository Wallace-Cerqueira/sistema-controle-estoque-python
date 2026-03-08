estoque = {}

with open('estoque.txt', 'r') as arquivo:
    for linha in arquivo:
        produto, qtd = linha.strip().split(';')
        estoque[produto] = int(qtd)

print(estoque)
