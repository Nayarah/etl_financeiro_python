import pandas as pd


def transform_finance_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # padronizar nomes
    df.columns = df.columns.str.lower()

    # parse de data
    df["data"] = pd.to_datetime(df["data"], errors="coerce")

    # remover linhas inválidas ANTES de derivar colunas
    df = df.dropna(subset=["data", "valor"])

    # regra de negócio: despesa negativa
    df.loc[df["tipo"] == "Despesas", "valor"] *= -1

    # colunas de controle
    df["ano"] = df["data"].dt.year
    df["mes"] = df["data"].dt.month
    df["ano_mes"] = df["data"].dt.to_period("M").astype(str)

    # validação simples
    df = df.dropna(subset=["data", "valor"])

    return df
