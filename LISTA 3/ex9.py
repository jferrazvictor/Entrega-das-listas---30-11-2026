# 9 - Controle de Estoque
produtos = []
quantidades = []

while True:
    print("\n--- CONTROLE DE ESTOQUE ---")
    print("1. Cadastrar Produto")
    print("2. Listar Estoque")
    print("3. Atualizar Quantidade")
    print("4. Excluir Produto")
    print("5. Sair")
    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        nome = input("Nome do produto: ")
        qtd = int(input("Quantidade: "))
        produtos.append(nome)
        quantidades.append(qtd)
        print("Produto cadastrado com sucesso!")

    elif opcao == "2":
        if len(produtos) == 0:
            print("Estoque vazio.")
        else:
            print("\nEstoque atual:")
            for i in range(len(produtos)):
                print("- {} : {} unidades".format(produtos[i], quantidades[i]))

    elif opcao == "3":
        nome = input("Nome do produto para atualizar: ")
        if nome in produtos:
            indice = produtos.index(nome)
            nova_qtd = int(input("Nova quantidade: "))
            quantidades[indice] = nova_qtd
            print("Quantidade atualizada!")
        else:
            print("Produto nao encontrado.")

    elif opcao == "4":
        nome = input("Nome do produto para excluir: ")
        if nome in produtos:
            indice = produtos.index(nome)
            produtos.pop(indice)
            quantidades.pop(indice)
            print("Produto excluido!")
        else:
            print("Produto nao encontrado.")

    elif opcao == "5":
        print("Saindo do sistema...")
        break

    else:
        print("Opcao invalida!")
