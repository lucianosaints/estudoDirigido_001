def cadastrar(lista, item):
    """Adiciona um item na lista se não for duplicado."""
    if item in lista:
        print("Item já existe na lista, não pode cadastrar duplicado.")
    else:
        lista.append(item)
        print("Item cadastrado com sucesso!")

def listar(lista):
    """Lista os itens cadastrados ou avisa se estiver vazia."""
    if not lista:
        print("Lista vazia.")
    else:
        for i, item in enumerate(lista, 1):
            print(f"{i}. {item}")

def remover(lista, numero):
    """Remove um item da lista pelo número."""
    if 1 <= numero <= len(lista):
        removido = lista.pop(numero - 1)
        print(f"Item '{removido}' removido com sucesso!")
    else:
        print("Número inválido.")

def main():
    itens = []
    while True:
        print("\n[1] Cadastrar item  [2] Listar itens  [3] Remover item  [0] Sair")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            nome = input("Digite o nome do item: ").strip()
            if nome:
                cadastrar(itens, nome)
            else:
                print("Nome não pode ser vazio.")
        elif opcao == "2":
            listar(itens)
        elif opcao == "3":
            listar(itens)
            if itens:
                try:
                    numero = int(input("Digite o número do item para remover: "))
                    remover(itens, numero)
                except ValueError:
                    print("Digite apenas números.")
        elif opcao == "0":
            print("Até mais!")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
