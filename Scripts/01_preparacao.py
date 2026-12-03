import polars as pl
from pathlib import Path

PASTA = Path("dados")
SAIDA = Path("saidas"); SAIDA.mkdir(exist_ok=True)

comps = [f"NU_NOTA_COMP{i}_AV{k}" for k in (1, 2) for i in range(1, 6)]
cols = (["NU_SEQUENCIAL", "SG_UF_PROVA", "TP_STATUS_REDACAO", "NU_NOTA_REDACAO",
         "TP_STATUS_REDACAO_AV1", "TP_STATUS_REDACAO_AV2",
         "NU_NOTA_AV1", "NU_NOTA_AV2", "NU_NOTA_AV3", "NU_NOTA_AV4"] + comps)

red = (pl.scan_parquet(PASTA / "RESULTADOS_2025.parquet")
         .select(cols)
         .filter(pl.col("NU_NOTA_AV1").is_not_null()))
status = ["TP_STATUS_REDACAO", "TP_STATUS_REDACAO_AV1", "TP_STATUS_REDACAO_AV2"]
red = red.with_columns(pl.col(status).cast(pl.Int8))

# divergência de status: quantos e quantos acionaram AV3
dv = red.filter(pl.col("TP_STATUS_REDACAO_AV1") != pl.col("TP_STATUS_REDACAO_AV2"))
print("status diferentes AV1 x AV2:", dv.select(pl.len()).collect().item())
print("  desses, com AV3:", dv.select(pl.col("NU_NOTA_AV3").is_not_null().sum()).collect().item())

# base de pares válidos + diferenças
base = (
    red.filter((pl.col("TP_STATUS_REDACAO_AV1") == 1) & (pl.col("TP_STATUS_REDACAO_AV2") == 1))
    .with_columns(
        (pl.col("NU_NOTA_AV1") - pl.col("NU_NOTA_AV2")).alias("dif_total"),
        *[(pl.col(f"NU_NOTA_COMP{i}_AV1") - pl.col(f"NU_NOTA_COMP{i}_AV2")).alias(f"dif_c{i}")
          for i in range(1, 6)],
        ((pl.col("NU_NOTA_AV1") + pl.col("NU_NOTA_AV2")) / 2).alias("media_av1_av2"),
        pl.col("NU_NOTA_AV3").is_not_null().alias("tem_av3"),
        pl.col("NU_NOTA_AV4").is_not_null().alias("tem_av4"),
    )
    .with_columns(
        pl.max_horizontal(*[pl.col(f"dif_c{i}").abs() for i in range(1, 6)]).alias("dif_comp_max")
    )
    .with_columns(
        ((pl.col("dif_total").abs() > 100) | (pl.col("dif_comp_max") > 80)).alias("regra_discrep")
    )
)
base.sink_parquet(SAIDA / "base_pares_validos.parquet")

chk = pl.read_parquet(SAIDA / "base_pares_validos.parquet")
print("linhas da base:", chk.height)
print("valores distintos de competência (AV1):", sorted(chk["NU_NOTA_COMP1_AV1"].unique().to_list()))