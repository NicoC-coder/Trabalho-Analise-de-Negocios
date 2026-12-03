import numpy as np
import polars as pl
from pathlib import Path
from scipy import stats

PASTA = Path("dados")
SAIDA = Path("saidas")
pl.Config.set_tbl_rows(40)
base = pl.read_parquet(SAIDA / "base_pares_validos.parquet")

# ---------- H4: anomalias da regra ----------
anom = base.filter(pl.col("regra_discrep") & ~pl.col("tem_av3"))
anom.select(["NU_SEQUENCIAL", "SG_UF_PROVA", "NU_NOTA_AV1", "NU_NOTA_AV2", "dif_total",
             "dif_comp_max", "NU_NOTA_REDACAO", "tem_av4"]).write_csv(SAIDA / "h4_anomalias.csv")
print("regra sem AV3:", anom.height)
print(anom.select(["dif_total", "dif_comp_max", "NU_NOTA_REDACAO"]).describe())
print("nota final = media AV1/AV2 nas anomalias:",
      anom.select((((pl.col("NU_NOTA_AV1") + pl.col("NU_NOTA_AV2")) / 2
                    - pl.col("NU_NOTA_REDACAO")).abs() < 0.5).mean()).item())

res = pl.scan_parquet(PASTA / "RESULTADOS_2025.parquet")
print("status diferentes sem AV3:")
print(res.filter(pl.col("NU_NOTA_AV1").is_not_null()
                 & (pl.col("TP_STATUS_REDACAO_AV1") != pl.col("TP_STATUS_REDACAO_AV2"))
                 & pl.col("NU_NOTA_AV3").is_null())
         .group_by(["TP_STATUS_REDACAO_AV1", "TP_STATUS_REDACAO_AV2"]).len().collect())
print("AV4 sem AV3:", res.filter(pl.col("NU_NOTA_AV4").is_not_null()
                                 & pl.col("NU_NOTA_AV3").is_null()).select(pl.len()).collect().item())

# ---------- base das redações com AV3 ----------
cols = (["NU_SEQUENCIAL", "NU_NOTA_REDACAO", "NU_NOTA_AV1", "NU_NOTA_AV2", "NU_NOTA_AV3", "NU_NOTA_AV4"]
        + [f"TP_STATUS_REDACAO_AV{k}" for k in (1, 2, 3)]
        + [f"NU_NOTA_COMP{i}_AV{k}" for k in (1, 2, 3) for i in range(1, 6)])
r3 = res.select(cols).filter(pl.col("NU_NOTA_AV3").is_not_null()).collect()
v = r3.filter((pl.col("TP_STATUS_REDACAO_AV1") == 1) & (pl.col("TP_STATUS_REDACAO_AV2") == 1)
              & (pl.col("TP_STATUS_REDACAO_AV3") == 1))
print("AV3 total:", r3.height, "| as 3 correções válidas:", v.height)

# ---------- H7: como a nota final é formada com AV3 (sem AV4) ----------
v7 = v.filter(pl.col("NU_NOTA_AV4").is_null())
a, b, c, f = (v7[x].to_numpy() for x in ["NU_NOTA_AV1", "NU_NOTA_AV2", "NU_NOTA_AV3", "NU_NOTA_REDACAO"])
t = np.sort(np.vstack([a, b, c]), axis=0)
cand = {
    "media das 3": (a + b + c) / 3,
    "media das 2 mais proximas": np.where((t[1] - t[0]) <= (t[2] - t[1]), (t[0] + t[1]) / 2, (t[1] + t[2]) / 2),
    "media AV3 e a mais proxima de AV1/AV2": (c + np.where(abs(c - a) <= abs(c - b), a, b)) / 2,
    "apenas AV3": c,
    "media AV1 e AV2": (a + b) / 2,
}
print("\nH7 (n =", len(f), ")")
for nome, x in cand.items():
    print(f"  {nome}: {(np.abs(x - f) < 0.5).mean() * 100:.2f}% batem com a nota final")

# ---------- H5: AV3 se alinha mais a AV1 ou a AV2? ----------
a5, b5, c5 = (v[x].to_numpy() for x in ["NU_NOTA_AV1", "NU_NOTA_AV2", "NU_NOTA_AV3"])
d13, d23 = np.abs(c5 - a5), np.abs(c5 - b5); dd = d13 - d23
print("\nH5: |AV3-AV1| media", d13.mean().round(2), "| |AV3-AV2| media", d23.mean().round(2))
print("  mais proximo de AV1:", (dd < 0).mean() * 100, "% | de AV2:", (dd > 0).mean() * 100,
      "% | empate:", (dd == 0).mean() * 100, "%")
print("  d pareado:", dd.mean() / dd.std(ddof=1), "| Wilcoxon p:", stats.wilcoxon(dd).pvalue)

# ---------- hipotese para AV4: AV3 diverge de AMBOS? ----------
def regra(x, y):
    return ((pl.col(f"NU_NOTA_AV{x}") - pl.col(f"NU_NOTA_AV{y}")).abs() > 100) | (
        pl.max_horizontal(*[(pl.col(f"NU_NOTA_COMP{i}_AV{x}") - pl.col(f"NU_NOTA_COMP{i}_AV{y}")).abs()
                            for i in range(1, 6)]) > 80)
print("\nAV4 x (AV3 diverge de AV1 e de AV2):")
print(v.with_columns((regra(3, 1) & regra(3, 2)).alias("diverge_ambos"),
                     pl.col("NU_NOTA_AV4").is_not_null().alias("tem_av4"))
       .group_by(["diverge_ambos", "tem_av4"]).len().sort(["diverge_ambos", "tem_av4"]))

# ---------- H6: UF ----------
uf = (base.group_by("SG_UF_PROVA")
          .agg(pl.len().alias("n"), pl.col("regra_discrep").sum().alias("k")).sort("SG_UF_PROVA"))
n, k = uf["n"].to_numpy().astype(float), uf["k"].to_numpy().astype(float)
p, z = k / n, 1.96
cen = (p + z**2 / (2 * n)) / (1 + z**2 / n)
meia = z * np.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / (1 + z**2 / n)
uf = uf.with_columns(pl.Series("pct", p * 100), pl.Series("ic_inf", (cen - meia) * 100),
                     pl.Series("ic_sup", (cen + meia) * 100)).sort("pct")
uf.write_csv(SAIDA / "h6_uf.csv"); print(uf)
chi2, pv, _, _ = stats.chi2_contingency(np.column_stack([k, n - k]))
print(f"H6: qui2={chi2:.0f} p={pv:.3g} V de Cramer={np.sqrt(chi2 / n.sum()):.3f}")

# ---------- diagnostico H2: variancia x kappa ----------
for j in range(1, 6):
    x = base[f"NU_NOTA_COMP{j}_AV1"].to_numpy() / 40
    y = base[f"NU_NOTA_COMP{j}_AV2"].to_numpy() / 40
    print(f"C{j}: dp niveis={x.std():.2f} | dif abs media={np.abs(x - y).mean():.3f} "
          f"| % dif>=2 niveis={(np.abs(x - y) >= 2).mean() * 100:.1f}")