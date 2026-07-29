import pandas as pd


def analise_exploratoria(df):

    print("=" * 50)
    print("ANÁLISE EXPLORATÓRIA")
    print("=" * 50)

    resultados = {}

    # ---------------------------------------
    # Indicadores Gerais
    # ---------------------------------------

    resultados["faturamento_total"] = df["total_venda"].sum()
    resultados["ticket_medio"] = df["total_venda"].mean()
    resultados["quantidade_vendas"] = len(df)
    resultados["clientes_unicos"] = df["nome_cliente"].nunique()
    resultados["produtos_unicos"] = df["nome_produto"].nunique()

    # ---------------------------------------
    # Vendas por categoria
    # ---------------------------------------

    resultados["categoria"] = (
        df.groupby("categoria")["total_venda"]
        .sum()
        .sort_values(ascending=False)
    )

    # ---------------------------------------
    # Vendas por estado
    # ---------------------------------------

    resultados["estado"] = (
        df.groupby("estado")["total_venda"]
        .sum()
        .sort_values(ascending=False)
    )

    # ---------------------------------------
    # Produtos mais vendidos
    # ---------------------------------------

    resultados["produtos"] = (
        df.groupby("nome_produto")["quantidade"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    # ---------------------------------------
    # Top 10 clientes
    # ---------------------------------------

    resultados["clientes"] = (
        df.groupby("nome_cliente")["total_venda"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    # ---------------------------------------
    # Segmentação de clientes
    # ---------------------------------------

    clientes = (
        df.groupby("nome_cliente")["total_venda"]
        .sum()
        .reset_index()
    )

    clientes["segmento"] = clientes["total_venda"].apply(
        lambda x: "VIP" if x >= 10000
        else "Premium" if x >= 5000
        else "Comum"
    )

    resultados["segmentacao"] = clientes

    # ---------------------------------------
    # Vendas por mês
    # ---------------------------------------

    resultados["mes"] = (
        df.groupby("mes")["total_venda"]
        .sum()
        .sort_index()
    )

    # ---------------------------------------
    # Impressão dos indicadores
    # ---------------------------------------

    print(f"\nFaturamento Total: R$ {resultados['faturamento_total']:.2f}")
    print(f"Ticket Médio: R$ {resultados['ticket_medio']:.2f}")
    print(f"Quantidade de Vendas: {resultados['quantidade_vendas']}")
    print(f"Clientes Únicos: {resultados['clientes_unicos']}")
    print(f"Produtos Únicos: {resultados['produtos_unicos']}")

    print("\nTop 10 Clientes")
    print(resultados["clientes"].to_string())

    print("\nProdutos Mais Vendidos")
    print(resultados["produtos"].to_string())

    print("\nFaturamento por Categoria")
    print(resultados["categoria"].to_string())

    print("\nFaturamento por Estado")
    print(resultados["estado"].to_string())

    print("\nSegmentação de Clientes")
    print(clientes["segmento"].value_counts().to_string())

    return resultados