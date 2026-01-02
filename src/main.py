from pathlib import Path
from extract import extract_finance_data
from transform import transform_finance_data
from load import load_result


def main():
    base_path = Path("data/raw")
    output_file = Path("data/processed/resultado_mensal.csv")

    df_raw = extract_finance_data(base_path)
    print(df_raw.head())
    print(df_raw.columns)

    df_transformed = transform_finance_data(df_raw)
    load_result(df_transformed, output_file)


if __name__ == "__main__":
    main()
