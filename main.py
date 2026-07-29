import pandas as pd

from Funcoes.limpar_dados import limpar_dados
from Funcoes.analise_exploratoria import analise_exploratoria
from Funcoes.visualizacoes import criar_graficos


def main():

    print("=" * 50)
    print("INICIANDO PROJETO")
    print("=" * 50)

    # ---------------------------------------
    # Leitura do arquivo
    # ---------------------------------------

    df = pd.read_csv("Dados/dados_venda_empresa1.csv")

    print("\nArquivo carregado com sucesso!")

    # ---------------------------------------
    # Limpeza dos dados
    # ---------------------------------------

    df = limpar_dados(df)

    # ---------------------------------------
    # Análise Exploratória
    # ---------------------------------------

    resultados = analise_exploratoria(df)

    # ---------------------------------------
    # Visualizações
    # ---------------------------------------

    criar_graficos(resultados)

    print("\nProjeto finalizado com sucesso!")


if __name__ == "__main__":
    main()