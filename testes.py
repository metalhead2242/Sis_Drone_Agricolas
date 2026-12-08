
from decimal import Decimal, InvalidOperation

# ==========================================
# SISTEMA DE GESTAO - DRONES AGRICOLAS
# ==========================================

NOME_EMPRESA = "AGRODRONE - TECNOLOGIA AGRICOLA"

# Produtos e valores totalmente ficticios
VENENOS = {
    1: {
        "nome": "AgroMax Premium",
        "preco_hectare": Decimal("35.00")
    },
    2: {
        "nome": "Campo Forte Plus",
        "preco_hectare": Decimal("42.50")
    },
    3: {
        "nome": "Green Protect",
        "preco_hectare": Decimal("28.00")
    },
    4: {
        "nome": "Ultra Crop",
        "preco_hectare": Decimal("50.00")
    }
}

# Dados do orçamento
veneno_escolhido = None
hectares = Decimal("0")
preco_servico = Decimal("0")


def linha():
    print("=" * 55)


def titulo(texto):
    linha()
    print(texto.center(55))
    linha()


def moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def ler_valor(mensagem):
    while True:
        try:
            valor = Decimal(input(mensagem).replace(",", "."))

            if valor < 0:
                print("Digite um valor positivo.")
                continue

            return valor

        except InvalidOperation:
            print("Valor invalido! Tente novamente.")


def listar_venenos():
    titulo("CATALOGO DE PRODUTOS")

    for codigo, produto in VENENOS.items():
        print(f"\nCodigo: {codigo}")
        print(f"Produto: {produto['nome']}")
        print(f"Custo ficticio por hectare: "
              f"{moeda(produto['preco_hectare'])}")

    linha()


def escolher_veneno():
    global veneno_escolhido

    listar_venenos()

    while True:
        try:
            codigo = int(input("\nDigite o codigo do produto: "))

            if codigo in VENENOS:
                veneno_escolhido = VENENOS[codigo]
                print("\nProduto selecionado com sucesso!")
                print("Produto:", veneno_escolhido["nome"])
                break

            print("Codigo inexistente. Tente novamente.")

        except ValueError:
            print("Digite um codigo valido.")


def definir_hectares():
    global hectares

    hectares = ler_valor(
        "\nInforme a quantidade de hectares: "
    )

    print(f"\nArea cadastrada: {hectares} hectares")


def definir_preco_servico():
    global preco_servico

    preco_servico = ler_valor(
        "\nInforme o preco do servico por hectare: R$ "
    )

    print("\nPreco do servico atualizado!")


def calcular_orcamento():
    if veneno_escolhido is None:
        print("\nERRO: Selecione um produto primeiro.")
        return

    if hectares <= 0:
        print("\nERRO: Informe a quantidade de hectares.")
        return

    if preco_servico <= 0:
        print("\nERRO: Informe o preco do servico.")
        return

    # Calculos financeiros
    custo_veneno = (
        veneno_escolhido["preco_hectare"] * hectares
    )

    custo_aplicacao = preco_servico * hectares

    total = custo_veneno + custo_aplicacao

    # Exibicao do orcamento
    titulo("ORCAMENTO DE SERVICOS AGRICOLAS")

    print(f"Empresa: {NOME_EMPRESA}")
    linha()

    print(f"Produto selecionado: {veneno_escolhido['nome']}")
    print(f"Area total: {hectares} hectares")

    linha()

    print("DETALHAMENTO DOS CUSTOS")
    print(
        f"Produto por hectare: "
        f"{moeda(veneno_escolhido['preco_hectare'])}"
    )
    print(f"Custo total do produto: {moeda(custo_veneno)}")

    print()
    print(f"Servico por hectare: {moeda(preco_servico)}")
    print(f"Custo total da aplicacao: {moeda(custo_aplicacao)}")

    linha()

    print(f"TOTAL GERAL: {moeda(total)}")

    linha()
    print("ORCAMENTO CALCULADO COM SUCESSO!")
    print("Valores ilustrativos e ficticios.")
    linha()


def menu():
    while True:
        titulo("AGRODRONE - GESTAO AGRICOLA")

        print("1 - Consultar catalogo de venenos")
        print("2 - Escolher veneno")
        print("3 - Informar quantidade de hectares")
        print("4 - Definir preco por hectare")
        print("5 - Calcular orcamento total")
        print("6 - Visualizar resumo do pedido")
        print("0 - Sair do sistema")

        linha()

        opcao = input("Selecione uma opcao: ")

        if opcao == "1":
            listar_venenos()

        elif opcao == "2":
            escolher_veneno()

        elif opcao == "3":
            definir_hectares()

        elif opcao == "4":
            definir_preco_servico()

        elif opcao == "5":
            calcular_orcamento()

        elif opcao == "6":
            titulo("RESUMO DO PEDIDO")

            print(
                "Produto:",
                veneno_escolhido["nome"]
                if veneno_escolhido else "Nao selecionado"
            )

            print(f"Hectares: {hectares}")
            print(f"Preco do servico/hectare: {moeda(preco_servico)}")

            if veneno_escolhido:
                print(
                    "Preco do produto/hectare:",
                    moeda(veneno_escolhido["preco_hectare"])
                )

            else:
                print("Preco do produto: Nao definido")

            linha()

        elif opcao == "0":
            titulo("ENCERRANDO SISTEMA")
            print("Obrigado por utilizar o AGRODRONE!")
            print("Sistema finalizado.")
            break

        else:
            print("\nOpcao invalida! Escolha novamente.")


# INICIALIZACAO DO PROGRAMA
if __name__ == "__main__":
    menu()
