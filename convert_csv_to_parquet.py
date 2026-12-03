import pandas as pd

def csv_to_parquet(csv_file_path, parquet_file_path):
    df = pd.read_csv(csv_file_path, sep=';', encoding='latin-1', low_memory=False)
    df.to_parquet(parquet_file_path, index=False)

csv_input_file = r'C:\Users\Luana Beraldo\Faculdade\microdados_enem_2025\dados_csv\RESULTADOS_2025.csv'
parquet_output_file = r'C:\Users\Luana Beraldo\Faculdade\microdados_enem_2025\dados_parquet\RESULTADOS_2025.parquet'

def read_and_display_parquet(parquet_file):
    df = pd.read_parquet(parquet_file)
    print(df)

parquet_file = r'C:\Users\Luana Beraldo\Faculdade\microdados_enem_2025\dados_parquet\RESULTADOS_2025.parquet'

if __name__ == "__main__":
    csv_to_parquet(csv_input_file,parquet_output_file)