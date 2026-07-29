import matplotlib.pyplot as plt


def criar_graficos(resultados):

    print("=" * 50)
    print("GERANDO GRÁFICOS")
    print("=" * 50)

    # ---------------------------------------
    # Faturamento por Categoria
    # ---------------------------------------

    plt.figure(figsize=(8, 5))

    resultados["categoria"].plot(kind="bar")

    plt.title("Faturamento por Categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Total de Vendas (R$)")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.show()

    # ---------------------------------------
    # Faturamento por Estado
    # ---------------------------------------

    plt.figure(figsize=(8, 5))

    resultados["estado"].plot(kind="bar")

    plt.title("Faturamento por Estado")
    plt.xlabel("Estado")
    plt.ylabel("Total de Vendas (R$)")
    plt.xticks(rotation=0)

    plt.tight_layout()
    plt.show()

    # ---------------------------------------
    # Top 10 Produtos
    # ---------------------------------------

    plt.figure(figsize=(10, 5))

    resultados["produtos"].plot(kind="bar")

    plt.title("Top 10 Produtos Mais Vendidos")
    plt.xlabel("Produto")
    plt.ylabel("Quantidade Vendida")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.show()

    # ---------------------------------------
    # Top 10 Clientes
    # ---------------------------------------

    plt.figure(figsize=(10, 5))

    resultados["clientes"].plot(kind="bar")

    plt.title("Top 10 Clientes")
    plt.xlabel("Cliente")
    plt.ylabel("Total Comprado (R$)")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.show()

    # ---------------------------------------
    # Vendas por Mês
    # ---------------------------------------

    plt.figure(figsize=(8, 5))

    resultados["mes"].plot(kind="line", marker="o")

    plt.title("Vendas por Mês")
    plt.xlabel("Mês")
    plt.ylabel("Total de Vendas (R$)")

    plt.tight_layout()
    plt.show()

    # ---------------------------------------
    # Segmentação de Clientes
    # ---------------------------------------

    plt.figure(figsize=(6, 6))

    resultados["segmentacao"]["segmento"].value_counts().plot(kind="pie", autopct="%1.1f%%")

    plt.title("Segmentação de Clientes")
    plt.ylabel("")

    plt.tight_layout()
    plt.show()

    print("\nGráficos gerados com sucesso!")