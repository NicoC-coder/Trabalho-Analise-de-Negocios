import numpy as np
import polars as pl
import matplotlib.pyplot as plt
from pathlib import Path
from scipy import stats

SAIDA = Path("saidas")
df = pl.read_parquet(SAIDA / "base_pares_validos.parquet")
rng = np.random.default_rng(42)

# ---------- H1: viés entre AV1 e AV2 na nota total ----------
a = df["NU_NOTA_AV1"].to_numpy(); b = df["NU_NOTA_AV2"].to_numpy()
d = a - b; n = len(d)
ccc = 2 * np.cov(a, b, ddof=0)[0, 1] / (a.var() + b.var() + (a.mean() - b.mean()) ** 2)
w = stats.wilcoxon(d)
h1 = pl.DataFrame({
    "n": [n], "media_dif": [d.mean()], "dp_dif": [d.std(ddof=1)],
    "limite_inf": [d.mean() - 1.96 * d.std(ddof=1)], "limite_sup": [d.mean() + 1.96 * d.std(ddof=1)],
    "d_cohen_pareado": [d.mean() / d.std(ddof=1)], "pearson": [np.corrcoef(a, b)[0, 1]],
    "ccc_lin": [ccc], "p_wilcoxon": [w.pvalue],
})
h1.write_csv(SAIDA / "h1_vies_total.csv"); print(h1)

idx = rng.choice(n, 300_000, replace=False); m = (a + b) / 2
plt.figure(figsize=(8, 5))
plt.hexbin(m[idx], d[idx], gridsize=60, bins="log", mincnt=1)
for y in (d.mean(), d.mean() - 1.96 * d.std(ddof=1), d.mean() + 1.96 * d.std(ddof=1)):
    plt.axhline(y, color="red", lw=1)
plt.xlabel("Média AV1/AV2"); plt.ylabel("AV1 − AV2"); plt.title("Bland-Altman (amostra de 300 mil)")
plt.colorbar(label="log10(contagem)"); plt.tight_layout()
plt.savefig(SAIDA / "h1_bland_altman.png", dpi=150); plt.close()

# ---------- H2: kappa ponderado por competência ----------
def kappa_quad(c):
    c = c.astype(float); N = c.sum(); k = c.shape[0]; i = np.arange(k)
    wt = (i[:, None] - i[None, :]) ** 2 / (k - 1) ** 2
    esp = np.outer(c.sum(1), c.sum(0)) / N
    return 1 - (wt * c).sum() / (wt * esp).sum()

linhas = []
for j in range(1, 6):
    x = (df[f"NU_NOTA_COMP{j}_AV1"].to_numpy() / 40).round().astype(int)
    y = (df[f"NU_NOTA_COMP{j}_AV2"].to_numpy() / 40).round().astype(int)
    assert max(x.max(), y.max()) <= 5 and min(x.min(), y.min()) >= 0
    conf = np.bincount(x * 6 + y, minlength=36).reshape(6, 6)
    N = conf.sum()
    boot = rng.multinomial(N, conf.ravel() / N, size=1000).reshape(-1, 6, 6)
    ks = np.array([kappa_quad(bm) for bm in boot])
    linhas.append({"competencia": j, "kappa_pond": kappa_quad(conf),
                   "ic95_inf": np.percentile(ks, 2.5), "ic95_sup": np.percentile(ks, 97.5),
                   "pct_exata": np.trace(conf) / N * 100,
                   "pct_ate_1_nivel": sum(np.trace(conf, offset=o) for o in (-1, 0, 1)) / N * 100})
h2 = pl.DataFrame(linhas)
h2.write_csv(SAIDA / "h2_kappa_competencias.csv"); print(h2)

# ---------- H3: discordância × nível da nota ----------
rho = stats.spearmanr(m[idx], np.abs(d[idx]))
print("Spearman (amostra 300 mil):", rho)

faixas = (df.with_columns((pl.col("media_av1_av2") // 200).clip(0, 4).cast(pl.Int8).alias("faixa"))
            .group_by("faixa")
            .agg(pl.len().alias("n"),
                 (pl.col("regra_discrep").mean() * 100).alias("pct_regra"),
                 pl.col("dif_total").abs().mean().alias("dif_abs_media"),
                 pl.col("regra_discrep").sum().alias("n_regra"))
            .sort("faixa"))
faixas.write_csv(SAIDA / "h3_faixas.csv"); print(faixas)

tab = np.column_stack([faixas["n_regra"].to_numpy(),
                       (faixas["n"] - faixas["n_regra"]).to_numpy()])
chi2, p, _, _ = stats.chi2_contingency(tab)
v = np.sqrt(chi2 / (tab.sum() * (min(tab.shape) - 1)))
print(f"qui-quadrado={chi2:.1f}  p={p:.3g}  V de Cramér={v:.3f}")