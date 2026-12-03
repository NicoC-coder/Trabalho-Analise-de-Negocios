from pathlib import Path
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq


def csv_to_parquet(csv_file_path, parquet_file_path, chunksize=100_000):
    output_path = Path(parquet_file_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    writer = None

    try:
        reader = pd.read_csv(
            csv_file_path,
            sep=';',
            encoding='latin-1',
            chunksize=chunksize,
            low_memory=False,
        )

        for chunk in reader:
            table = pa.Table.from_pandas(chunk, preserve_index=False)
            if writer is None:
                writer = pq.ParquetWriter(output_path, table.schema)
            writer.write_table(table)
    finally:
        if writer is not None:
            writer.close()


def read_and_display_parquet(parquet_file):
    df = pd.read_parquet(parquet_file)
    print(df.shape)
    print(df.head())


csv_input_file = r'C:\Users\Luana Beraldo\Faculdade\.venv\microdados_enem_2025\dados_csv\RESULTADOS_2025.csv'
parquet_output_file = r'C:\Users\Luana Beraldo\Faculdade\.venv\microdados_enem_2025\dados_parquet\RESULTADOS_2025.parquet'

if __name__ == "__main__":
    csv_to_parquet(csv_input_file, parquet_output_file)
    read_and_display_parquet(parquet_output_file)