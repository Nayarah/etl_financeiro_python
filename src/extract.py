import pandas as pd
from pathlib import Path


def extract_finance_data(base_path: Path) -> pd.DataFrame:
    dataframes = []

    for tipo in ["despesas", "receitas"]:
        pasta = base_path / tipo
        print(f"\n🔍 Procurando em: {pasta}")

        for arquivo in pasta.glob("*.csv"):
            # leitura correta (separador e encoding)
            print(f"\n🔍 Procurando em: {pasta}")

            df = pd.read_csv(arquivo, sep=";", encoding="utf-8")

            # normalizar colunas
            df.columns = df.columns.str.lower()

            # filial vem do nome do arquivo
            # exemplo: despesas_mg.csv → MG
            filial = arquivo.stem.split("_")[-1].upper()
            df["filial"] = filial

            if tipo == "despesas":
                df = df.rename(
                    columns={"tipo de despesa": "categoria", "descrição": "descricao"}
                )
                df["tipo"] = "despesa"

            else:  # receitas
                df = df.rename(
                    columns={"canal de venda": "descricao", "receita": "valor"}
                )
                df["tipo"] = "receita"

            dataframes.append(df)

    return pd.concat(dataframes, ignore_index=True)
