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

from datetime import datetime
import json

usuario1 = 'admin'
senha1 = '1234'

cadastro_funcionario = {}
cadastro_produto = {}
estoque = {}
historico = []

# ---------- Funções de salvamento e carregamento ----------

def salvar_funcionarios():
    with open("funcionarios.txt", "w") as f:
        for codigo, nome in cadastro_funcionario.items():
            f.write(f"{codigo};{nome}\n")

def carregar_funcionarios():
    try:
        with open("funcionarios.txt", "r") as f:
            for linha in f:
                codigo, nome = linha.strip().split(";")
                cadastro_funcionario[codigo] = nome
    except FileNotFoundError:
        pass

def salvar_produtos():
    with open("produtos.txt", "w") as f:
        for codigo, nome in cadastro_produto.items():
            f.write(f"{codigo};{nome}\n")

def carregar_produtos():
    try:
        with open("produtos.txt", "r") as f:
            for linha in f:
                codigo, nome = linha.strip().split(";")
                cadastro_produto[codigo] = nome
    except FileNotFoundError:
        pass

def salvar_estoque():
    with open("estoque.txt", "w") as f:
        for codigo, qtd in estoque.items():
            f.write(f"{codigo};{qtd}\n")

def carregar_estoque():
    try:
        with open("estoque.txt", "r") as f:
            for linha in f:
                codigo, qtd = linha.strip().split(";")
                estoque[codigo] = int(qtd)
    except FileNotFoundError:
        pass

def salvar_historico():
    with open("historico.txt", "w") as f:
        json.dump(historico, f, indent=4)

def carregar_historico():
    global historico
    try:
        with open("historico.txt", "r") as f:
            historico = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        historico = []

# ---------- Funções principais ----------

def menu():
    print("="*30)
    print("1 - Cadastrar funcionário")
    print("2 - Cadastrar produto")
    print("3 - Entrada de produto")
    print("4 - Saída de produto")
    print("5 - Mostrar estoque")
    print("6 - Mostrar histórico")
    print("7 - Encerrar programa")
    print("="*30)

def login_geral():
    user = input("Qual usuário: ")
    senha = input("Qual senha: ")
    return user == usuario1 and senha == senha1

def login():
    usuario = input("Digite seu login: ").strip().lower()
    senha = input("Digite sua senha: ").strip()
    return usuario == usuario1 and senha == senha1

def codigo_funcionario():
    codigo = input("Digite o código do funcionário: ").strip()
    if codigo in cadastro_funcionario:
        return codigo
    else:
        print("Funcionário não encontrado.")
        return None

# ---------- Cadastro ----------

def cadastrar_funcionario():
    codigo = input("Atribua um código ao funcionário: ").strip()
    nome = input("Digite o nome do funcionário: ").strip().lower()
    cadastro_funcionario[codigo] = nome
    print("Funcionário cadastrado com sucesso!")

    historico.append({
        "tipo": "cadastro funcionário",
        "código": codigo,
        "nome": nome,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M")
    })

    salvar_funcionarios()
    salvar_historico()

def cadastrar_produto():
    codigo = input("Digite o código do produto: ").strip()
    nome = input("Digite o nome do produto: ").strip().lower()
    cadastro_produto[codigo] = nome
    print("Produto cadastrado com sucesso!")

    historico.append({
        "tipo": "cadastro produto",
        "código": codigo,
        "produto": nome,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M")
    })

    salvar_produtos()
    salvar_historico()

# ---------- Entrada e saída ----------

def entrada_produto():
    codigo = input("Digite o código do produto: ").strip()
    if codigo not in cadastro_produto:
        print("Produto não encontrado!")
        return
    qtd = int(input("Digite a quantidade de entrada: "))
    if qtd <= 0:
        print("Quantidade inválida!")
        return

    func_codigo = codigo_funcionario()
    if not func_codigo:
        return
    func_nome = cadastro_funcionario[func_codigo]

    estoque[codigo] = estoque.get(codigo, 0) + qtd
    print("Entrada registrada com sucesso!")

    historico.append({
        "tipo": "entrada",
        "código": codigo,
        "produto": cadastro_produto[codigo],
        "qtd": qtd,
        "funcionário": func_nome,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M")
    })

    salvar_estoque()
    salvar_historico()

def sair_produto():
    codigo = input("Digite o código do produto: ").strip()
    if codigo not in cadastro_produto or codigo not in estoque:
        print("Produto não encontrado ou sem estoque!")
        return
    qtd = int(input("Digite a quantidade de saída: "))
    if qtd <= 0 or qtd > estoque[codigo]:
        print("Quantidade inválida ou maior que estoque!")
        return

    func_codigo = codigo_funcionario()
    if not func_codigo:
        return
    func_nome = cadastro_funcionario[func_codigo]

    estoque[codigo] -= qtd
    print("Saída registrada com sucesso!")

    historico.append({
        "tipo": "saida",
        "código": codigo,
        "produto": cadastro_produto[codigo],
        "qtd": qtd,
        "funcionário": func_nome,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M")
    })

    salvar_estoque()
    salvar_historico()

# ---------- Exibição ----------

def mostrar_estoque():
    if not estoque:
        print("Estoque vazio!")
        return
    for codigo, qtd in estoque.items():
        print(f"{cadastro_produto[codigo]} ({codigo}): {qtd}")

def mostrar_historico():
    if not historico:
        print("Histórico vazio!")
        return
    for item in historico:
        print("-"*30)
        for chave, valor in item.items():
            print(f"{chave.capitalize()}: {valor}")
    print("-"*30)

# ---------- Carregar dados ao iniciar ----------

carregar_funcionarios()
carregar_produtos()
carregar_estoque()
carregar_historico()

# ---------- Programa principal ----------

if login_geral():
    print("Login bem-sucedido!")
    while True:
        menu()
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            if login():
                cadastrar_funcionario()
            else:
                print("Funcionário não autorizado!")
        elif opcao == "2":
            if login():
                cadastrar_produto()
            else:
                print("Funcionário não autorizado!")
        elif opcao == "3":
            entrada_produto()
        elif opcao == "4":
            sair_produto()
        elif opcao == "5":
            mostrar_estoque()
        elif opcao == "6":
            mostrar_historico()
        elif opcao == "7":
            print("Encerrando o programa...")
            break
        else:
            print("Opção inválida!")
else:
    print("Login não autorizado!")

