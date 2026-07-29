
import pandas as pd

def limpar_dados(df):
    """
    def limpar_dados(df): criando funcao limpar dados que precisa
    de um data frame para funcionar

    Etapas:
    - Remove linhas totalmente vazias
    - Remove registros duplicados
    - Remove espaços extras nos nomes das colunas
    - Remove espaços extras nos valores de texto
    - Preenche valores nulos
    - Converte colunas de data (caso existam)
    """

    print("=" * 50)
    print("INICIANDO LIMPEZA DOS DADOS")
    print("=" * 50)

    # ---------------------------------------
    #    Quantidade inicial de registros
    # ---------------------------------------

    print(f"\nRegistros iniciais: {len(df)}")

    # ---------------------------------------
    # Remove linhas completamente vazias
    # ---------------------------------------

    linhas_antes = len(df)

    df = df.dropna(how="all")

    print(f"Linhas totalmente vazias removidas: {linhas_antes - len(df)}")

    # ---------------------------------------
    # Remove registros duplicados
    # ---------------------------------------

    linhas_antes = len(df)

    df = df.drop_duplicates()

    print(f"Duplicatas removidas: {linhas_antes - len(df)}")

    # ---------------------------------------
    # Remove espaços dos nomes das colunas
    # ---------------------------------------

    df.columns = df.columns.str.strip()

    # ---------------------------------------
    # Remove espaços extras nas colunas texto
    # ---------------------------------------

    colunas_texto = df.select_dtypes(include="object").columns

    for coluna in colunas_texto:
        df[coluna] = df[coluna].astype(str).str.strip()

    print("Espaços extras removidos.")

    """-Primeiro código obtem somente o nome de cada coluna que o tipo é object
    -Segundo código limpa cada coluna individualmente no tipo str e retira os espaços"""

    # ---------------------------------------
    # Preenche valores nulos numéricos
    # ---------------------------------------

    colunas_numericas = df.select_dtypes(include="number").columns

    for coluna in colunas_numericas:

     if df[coluna].isnull().sum() > 0:

        mediana = df[coluna].median()

        df[coluna] = df[coluna].fillna(mediana)

        print(f"Nulos preenchidos na coluna '{coluna}' (mediana).")

    """faz o mesmo que o codigo anterior, porém procura valores numericos nulos e substitui com a mediana"""

    # ---------------------------------------
    # Preenche valores nulos texto
    # ---------------------------------------

    for coluna in colunas_texto:

        if df[coluna].isnull().sum() > 0:

            df[coluna] = df[coluna].fillna("Não informado")

            print(f"Nulos preenchidos na coluna '{coluna}'.")

    # ---------------------------------------
    # Converte colunas de data automaticamente
    # ---------------------------------------

    for coluna in df.columns:

        if "data" in coluna.lower():

            try:

                df[coluna] = pd.to_datetime(
                    df[coluna],
                    format="%Y-%m-%d",
                    errors="coerce"
                ).dt.date
                
                print(f"Coluna '{coluna}' convertida para Data.")

            except:

                pass

    # ---------------------------------------
    # Remove linhas onde TODAS as datas ficaram inválidas
    # (caso exista alguma coluna de data)
    # ---------------------------------------

    # ---------------------------------------
    # Remove colunas completamente vazias
    # ---------------------------------------

    colunas_antes = len(df.columns)

    df = df.dropna(axis=1, how="all")

    print(f"Colunas vazias removidas: {colunas_antes - len(df.columns)}")

    # ---------------------------------------
    # Resumo
    # ---------------------------------------

    print("\nLimpeza concluída!")

    print(f"Total de registros finais: {len(df)}")

    print(f"Total de colunas: {len(df.columns)}")

    print("=" * 50)

    return df